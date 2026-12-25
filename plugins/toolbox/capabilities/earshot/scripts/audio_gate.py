#!/usr/bin/env python3
"""Sound-effect screen and master loudness gate, measured with ffmpeg only.

Our own FrameCore Works code (Apache-2.0, like the rest of Toolbox's wrappers). It needs ffmpeg on PATH and no
Earshot runtime, models, network or Python packages, so it works before `runtime.py install` and in the light tier.

  screen <file or folder>... [--bed music.wav] [--over-bed 4] [--max-len S] [--json]
      Measures every sound effect and rejects the ones that are boomy (most energy under 150 Hz), hissy (most
      energy over 8 kHz), too long for their role (a whoosh or riser over 1.2 s, any other one-shot over 2.5 s of
      sound), or clipping (true peak over -0.1 dBTP). Too quiet (windowed RMS under -40 dBFS) is fix_gain, not a
      reject. With --bed, each kept effect gets gain_db: the change that puts its loudest 50 ms at the bed's RMS
      plus --over-bed dB, a starting level to check in the mix, not a final one. Exit 1 when anything is rejected.
  master <file> [--target -14] [--tolerance 1] [--tp-max -1] [--lra 11] [--json]
      The delivery gate: integrated loudness within target +- tolerance and true peak at or under tp-max (the
      FrameCore rule: -14 LUFS, TP <= -1 dBTP, for every master, also from a generator or another tool). It also
      runs ffmpeg's two-pass loudnorm against the same target to null and reports normalization_type: "dynamic"
      means a linear=true fix would silently fall back to dynamic compression. Exit 1 on FAIL.
  loudnorm-check <ffmpeg log>
      Reads the JSON that loudnorm printed (print_format=json) in a second, linear=true pass and exits 1 when
      normalization_type is not "linear", so a render step can refuse a silently compressed master.

Numbers are measurements, not a listening test: a kept effect still needs Earshot's readings or a person's ears.
"""
import argparse
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

PREFIX = 'audio_gate: '
AUDIO = {'.wav', '.aif', '.aiff', '.flac', '.mp3', '.ogg', '.m4a', '.aac', '.opus', '.caf'}
WHOOSH_WORDS = ('whoosh', 'swish', 'swoosh', 'riser', 'rise', 'sweep', 'woosh', 'swell')
WHOOSH_MAX_S = 1.2
ONESHOT_MAX_S = 2.5
LOW_HZ, HIGH_HZ = 150, 8000
BOOMY_SHARE = 0.65      # share of power under LOW_HZ
HISSY_SHARE = 0.35      # share of power over HIGH_HZ
CLIP_TP_DB = -0.1
QUIET_RMS_DB = -40.0
SILENCE_DB = -50
TIMEOUT = 300


def analysis_log(path, *args):
    """Run one ffmpeg analysis pass to null and return its log."""
    cmd = ['ffmpeg', '-hide_banner', '-nostdin', '-nostats', '-i', str(path), *args, '-f', 'null', '-']
    done = subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT)
    if done.returncode != 0:
        raise RuntimeError(f'ffmpeg could not read {path}: ' + (done.stderr.strip().splitlines() or ['no output'])[-1])
    return done.stderr


def ffmpeg(path, af):
    # Keep normal FFmpeg stream selection for masters and reference beds.
    return analysis_log(path, '-vn', '-af', af)


def number(text):
    text = text.strip()
    if text in ('-inf', 'inf', '-', ''):
        return -math.inf if text != 'inf' else math.inf
    return float(text)


def last(pattern, log):
    found = re.findall(pattern, log)
    return number(found[-1]) if found else None


def astats(log):
    return {'rms_db': last(r'RMS level dB:\s*(\S+)', log), 'rms_peak_db': last(r'RMS peak dB:\s*(\S+)', log),
            'peak_db': last(r'Peak level dB:\s*(\S+)', log)}


def ebur128(log):
    summary = log[log.rfind('Summary:'):] if 'Summary:' in log else log
    true_peak = re.search(r'True peak:\s*Peak:\s*(\S+)', summary, re.S)
    return {'integrated_lufs': last(r'I:\s*(\S+) LUFS', summary), 'lra_lu': last(r'LRA:\s*(\S+) LU', summary),
            'true_peak_db': number(true_peak.group(1)) if true_peak else None}


def parse_loudnorm(log):
    blocks = re.findall(r'\{[^{}]*"input_i"[^{}]*\}', log, re.S)
    return json.loads(blocks[-1]) if blocks else None


def audio_info(path):
    done = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries',
                           'stream=sample_rate,duration:format=duration', '-of', 'json', str(path)],
                          capture_output=True, text=True, timeout=TIMEOUT)
    info = json.loads(done.stdout or '{}')
    stream = next(iter(info.get('streams', [])), {})
    total = stream.get('duration') or info.get('format', {}).get('duration')
    return (float(total) if total and total != 'N/A' else None), int(stream.get('sample_rate') or 0)


def active_length(log, total, decoded=None):
    """Seconds to the last quiet tail. FFmpeg can close that silence at decoded EOF."""
    opened = None
    for edge, value in re.findall(r'silence_(start|end):\s*(\S+)', log):
        if edge == 'start':
            opened = float(value)
        elif opened is not None:
            end = decoded if decoded is not None else total
            # Permit the rounding of the printed timestamps, not a whole audio packet.
            if end is None or abs(float(value) - end) > .0005:
                opened = None
    if opened is not None:
        return round(max(0.0, opened), 3)
    return round(total, 3) if total is not None else None


def share(band_db, full_db):
    if band_db is None or full_db is None or math.isinf(full_db) or math.isinf(band_db):
        return 0.0
    return round(min(1.0, 10 ** ((band_db - full_db) / 10)), 3)


def sfx_logs(path):
    """Read the first track once. Older builds may lack instance labels in their summaries."""
    full = f'ebur128=peak=true,silencedetect=n={SILENCE_DB}dB:d=0.05'
    low = f'lowpass=f={LOW_HZ},lowpass=f={LOW_HZ}'
    high = f'highpass=f={HIGH_HZ},highpass=f={HIGH_HZ}'
    graph = (f'[0:a:0]asetpts=PTS-STARTPTS,asplit=3[f][l][h];[f]astats@all,{full}[a];'
             f'[l]{low},astats@low[b];[h]{high},astats@high[c]')
    try:
        log = analysis_log(path, '-filter_complex', graph, '-map', '[a]', '-map', '[b]', '-map', '[c]')
    except RuntimeError:
        log = ''
    bands = ['\n'.join(line for line in log.splitlines() if f'[astats@{name} ' in line)
             for name in ('all', 'low', 'high')]
    if all('Overall' in band and 'RMS level dB:' in band for band in bands) and 'RMS peak dB:' in bands[0] and 'True peak:' in log:
        return log, *bands

    def first_track(chain):
        return analysis_log(path, '-map', '0:a:0', '-af', chain)

    log = first_track('asetpts=PTS-STARTPTS,astats,' + full)
    return log, log, first_track(low + ',astats'), first_track(high + ',astats')


def measure_sfx(path):
    total, rate = audio_info(path)
    log, full, bass, treble = sfx_logs(path)
    stats, low, high = map(astats, (full, bass, treble))
    loud = ebur128(log)
    count = last(r'Number of samples:\s*(\d+)', full)
    decoded = count / rate if count is not None and rate else None
    return {'file': str(path), 'duration_s': round(total, 3) if total is not None else None, 'active_s': active_length(log, total, decoded),
            'rms_db': stats['rms_db'], 'rms_peak_db': stats['rms_peak_db'], 'true_peak_db': loud['true_peak_db'],
            'low_share': share(low['rms_db'], stats['rms_db']), 'high_share': share(high['rms_db'], stats['rms_db'])}


def max_length(name, override):
    if override is not None:
        return override
    lower = Path(name).name.lower()
    return WHOOSH_MAX_S if any(word in lower for word in WHOOSH_WORDS) else ONESHOT_MAX_S


def sfx_flags(m, max_len):
    flags = []
    if m.get('low_share', 0) > BOOMY_SHARE:
        flags.append('boomy')
    if m.get('high_share', 0) > HISSY_SHARE:
        flags.append('hissy')
    length = m['active_s'] if m.get('active_s') is not None else m.get('duration_s')
    if length is not None and length > max_len:
        flags.append('too_long')
    if m.get('true_peak_db') is not None and m['true_peak_db'] > CLIP_TP_DB:
        flags.append('clipping')
    # A finite but quiet signal can be amplified. Digital silence cannot.
    if m.get('rms_db') == -math.inf:
        flags.append('silent')
    rms_peak = m.get('rms_peak_db')
    if rms_peak is None or rms_peak < QUIET_RMS_DB:
        flags.append('too_quiet')
    return flags


def files(paths):
    for raw in paths:
        p = Path(raw)
        if p.is_dir():
            yield from sorted(f for f in p.rglob('*') if f.is_file() and f.suffix.lower() in AUDIO)
        elif p.is_file():
            yield p
        else:
            raise FileNotFoundError(f'not found: {p}')


def json_values(value):
    """FFmpeg reports silent levels as -inf. JSON uses null for an unavailable number."""
    if isinstance(value, dict):
        return {k: json_values(v) for k, v in value.items()}
    if isinstance(value, list):
        return [json_values(v) for v in value]
    return None if isinstance(value, float) and not math.isfinite(value) else value


def screen(args):
    bed = None
    if args.bed:
        b = astats(ffmpeg(args.bed, 'astats'))
        bed = {'file': str(args.bed), 'rms_db': b['rms_db']}
    rows = []
    for path in files(args.paths):
        m = measure_sfx(path)
        limit = max_length(path.name, args.max_len)
        flags = sfx_flags(m, limit)
        m.update(max_len_s=limit, flags=flags,
                 verdict='reject' if set(flags) - {'too_quiet'} else 'fix_gain' if flags else 'keep')
        if bed and all(v is not None and math.isfinite(v) for v in (bed['rms_db'], m['rms_peak_db'])):
            m['gain_db'] = round(bed['rms_db'] + args.over_bed - m['rms_peak_db'], 1)
        rows.append(m)
    if not rows:
        raise FileNotFoundError('no audio files found')
    report = {'tool': 'audio_gate screen', 'bed': bed, 'over_bed_db': args.over_bed if bed else None,
              'thresholds': {'boomy_low_share': BOOMY_SHARE, 'low_hz': LOW_HZ, 'hissy_high_share': HISSY_SHARE,
                             'high_hz': HIGH_HZ, 'whoosh_max_s': WHOOSH_MAX_S, 'oneshot_max_s': ONESHOT_MAX_S,
                             'clip_true_peak_db': CLIP_TP_DB, 'quiet_rms_peak_db': QUIET_RMS_DB},
              'sounds': rows, 'kept': sum(r['verdict'] != 'reject' for r in rows),
              'rejected': sum(r['verdict'] == 'reject' for r in rows),
              'note': 'Measurements only; choose among kept effects by listening (Earshot rank/match) or by ear.'}
    if args.json:
        print(json.dumps(json_values(report), indent=2, allow_nan=False))
    else:
        for r in rows:
            gain = f", gain {r['gain_db']:+.1f} dB" if 'gain_db' in r else ''
            print(f"{r['verdict']:8} {Path(r['file']).name}: {', '.join(r['flags']) or 'ok'} "
                  f"(len {r['active_s']} s, low {r['low_share']}, high {r['high_share']}, TP {r['true_peak_db']}{gain})")
        print(f"kept {report['kept']}, rejected {report['rejected']}")
    return 1 if report['rejected'] else 0


def master_verdict(m, target, tolerance, tp_max):
    if not all(math.isfinite(x) for x in (target, tolerance, tp_max)) or tolerance < 0:
        return {'verdict': 'FAIL', 'problems': ['invalid master thresholds']}
    problems = []
    lufs, tp = m.get('integrated_lufs'), m.get('true_peak_db')
    if lufs is None or not math.isfinite(lufs) or lufs < target - tolerance:
        problems.append(f'too_quiet: {lufs} LUFS (target {target} +- {tolerance})')
    elif lufs > target + tolerance:
        problems.append(f'too_loud: {lufs} LUFS (target {target} +- {tolerance})')
    if tp is None or not math.isfinite(tp) or tp > tp_max:
        problems.append(f'true_peak_over: {tp} dBTP (max {tp_max})')
    return {'verdict': 'FAIL' if problems else 'PASS', 'problems': problems}


def master(args):
    m = ebur128(ffmpeg(args.file, 'ebur128=peak=true'))
    result = master_verdict(m, args.target, args.tolerance, args.tp_max)
    base = f'loudnorm=I={args.target}:TP={args.tp_max}:LRA={args.lra}'
    first = parse_loudnorm(ffmpeg(args.file, base + ':print_format=json'))
    loudnorm, linear = {}, None
    if first and first.get('input_i') not in (None, '-inf'):
        second = parse_loudnorm(ffmpeg(args.file, base + ':linear=true:print_format=json' + ''.join(
            f':measured_{k}={first["input_" + k.lower()]}' for k in ('I', 'TP', 'LRA')) +
            f':measured_thresh={first["input_thresh"]}:offset={first["target_offset"]}'))
        loudnorm = second or {}
        linear = loudnorm.get('normalization_type') == 'linear'
    report = {'tool': 'audio_gate master', 'file': str(args.file), 'target_lufs': args.target,
              'tolerance_lu': args.tolerance, 'true_peak_max_db': args.tp_max, **m, **result,
              'loudnorm': {'lra_target': args.lra, 'normalization_type': loudnorm.get('normalization_type')},
              'linear_possible': linear}
    if result['verdict'] == 'FAIL':
        report['fix_hint'] = ('two-pass loudnorm with linear=true keeps the dynamics' if linear else
                              'loudnorm would fall back to dynamic compression: lower the peaks (limiter) or allow a '
                              'wider LRA first, then normalize linearly; check normalization_type after the fix')
    if args.json:
        print(json.dumps(json_values(report), indent=2, allow_nan=False))
    else:
        print(f"{result['verdict']}: {m['integrated_lufs']} LUFS, true peak {m['true_peak_db']} dBTP, LRA {m['lra_lu']} LU "
              f"(target {args.target} +- {args.tolerance}, TP <= {args.tp_max}); loudnorm mode "
              f"{loudnorm.get('normalization_type') or 'n/a'}")
        for p in result['problems']:
            print('  ' + p)
        if 'fix_hint' in report:
            print('  fix: ' + report['fix_hint'])
    return 1 if result['verdict'] == 'FAIL' else 0


def loudnorm_check(args):
    data = parse_loudnorm(Path(args.log).read_text(errors='replace'))
    if not data:
        print(PREFIX + 'no loudnorm JSON (print_format=json) in that log', file=sys.stderr)
        return 2
    kind = data.get('normalization_type')
    print(f'normalization_type {kind}' + ('' if kind == 'linear' else
          ': the master was compressed dynamically, not just turned up or down'))
    return 0 if kind == 'linear' else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('screen')
    p.add_argument('paths', nargs='+')
    p.add_argument('--bed', type=Path)
    p.add_argument('--over-bed', type=float, default=4.0)
    p.add_argument('--max-len', type=float, default=None)
    p.add_argument('--json', action='store_true')
    p = sub.add_parser('master')
    p.add_argument('file', type=Path)
    p.add_argument('--target', type=float, default=-14.0)
    p.add_argument('--tolerance', type=float, default=1.0)
    p.add_argument('--tp-max', type=float, default=-1.0)
    p.add_argument('--lra', type=float, default=11.0)
    p.add_argument('--json', action='store_true')
    p = sub.add_parser('loudnorm-check')
    p.add_argument('log', type=Path)
    args = parser.parse_args(argv)
    if any(isinstance(x, float) and not math.isfinite(x) for x in vars(args).values()):
        parser.error('use finite numbers for audio settings')
    if args.cmd == 'master' and args.tolerance < 0:
        parser.error('--tolerance must be nonnegative')
    if not shutil.which('ffmpeg') and args.cmd != 'loudnorm-check':
        print(PREFIX + 'ffmpeg is not installed here', file=sys.stderr)
        return 1
    try:
        return {'screen': screen, 'master': master, 'loudnorm-check': loudnorm_check}[args.cmd](args)
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        print(PREFIX + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
