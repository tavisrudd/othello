from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from shutil import copytree, copy2
from subprocess import run, TimeoutExpired
from tempfile import TemporaryDirectory
import sys

ROOT = Path(__file__).resolve().parents[1]
CHECKS = (
    '04_foundations/exact_orbits.py', '04_foundations/sos.py',
    '03_exact_geometry/01_six_oscillators/verify_degree.py',
    '03_exact_geometry/01_six_oscillators/verify_orbits.py',
    '03_exact_geometry/01_six_oscillators/verify_graph.py',
    '03_exact_geometry/02_ten_oscillators/certificates/certify_order10.py',
    '01_noise_chooses_six_states/certificates/check_constants.py',
    '06_audits/01_red_team_I-IV/independent_checks.py',
)
EXPERIMENTS = (
    '04_foundations/explore.py', '04_foundations/deform.py',
    '05_other_frontiers/experiments.py',
    '03_exact_geometry/01_six_oscillators/explore_anisotropy.py',
    '01_noise_chooses_six_states/certificates/estimate_constant.py',
    '01_noise_chooses_six_states/certificates/explore_order10.py',
)
TEX = (
    '00_overview/overview.tex', '01_noise_chooses_six_states/main.tex',
    '02_visual_proof/noise_visual_proof.tex',
    '03_exact_geometry/01_six_oscillators/main.tex',
    '03_exact_geometry/02_ten_oscillators/main.tex',
    '04_foundations/main.tex', '05_other_frontiers/main.tex',
)

def verify():
    records = [line.split('  ', 1) for line in (ROOT/'SHA256SUMS').read_text().splitlines() if line]
    failures = [name for digest, name in records if not (ROOT/name).is_file() or sha256((ROOT/name).read_bytes()).hexdigest() != digest]
    if failures:
        print('FAILED:', *failures, sep='\n')
        return 1
    print(f'All {len(records)} recorded file hashes match.')
    return 0

def execute(cmd, cwd, log, timeout):
    with log.open('wb') as fp:
        fp.write(f'COMMAND: {cmd!r}\n'.encode()); fp.flush()
        try:
            result = run(cmd, cwd=cwd, stdout=fp, stderr=-2, timeout=timeout, check=False)
            fp.write(f'\nEXIT CODE: {result.returncode}\n'.encode())
            return result.returncode
        except TimeoutExpired:
            fp.write(f'\nTIMEOUT after {timeout} seconds; not a completed replay.\n'.encode())
            return 124
        except OSError as exc:
            fp.write(f'\nERROR: {exc}\n'.encode()); return 1

def replay(paths, output, timeout):
    results = []
    for name in paths:
        path = ROOT/name
        log = output/(name.replace('/', '__')+'.log')
        print(f'Running {name}', flush=True)
        status = execute([sys.executable, path.name], path.parent, log, timeout)
        results.append((name, status))
        print(f'  exit {status}', flush=True)
    (output/'SUMMARY.tsv').write_text('script\texit_code\n'+''.join(f'{p}\t{rc}\n' for p, rc in results))
    return int(any(rc for _, rc in results))

def rebuild(output, timeout):
    results = []
    with TemporaryDirectory(prefix='conference-build-') as tmp:
        work = Path(tmp)/'bundle'
        copytree(ROOT, work, ignore=lambda p, names: {'90_archive', '07_reproducibility', '06_audits'}.intersection(names) if Path(p)==ROOT else set())
        for name in TEX:
            source = work/name
            prefix = name.removesuffix('.tex').replace('/', '__')
            print(f'Building {name}', flush=True)
            status = 0
            for pass_no in (1,2):
                status = execute(['pdflatex','-interaction=nonstopmode','-halt-on-error',source.name], source.parent, output/f'{prefix}.pass{pass_no}.log',timeout)
                if status:
                    break
            if not status:
                copy2(source.with_suffix('.pdf'), output/f'{prefix}.pdf')
            results.append((name,status))
            print(f'  exit {status}', flush=True)
    (output/'SUMMARY.tsv').write_text('source\texit_code\n'+''.join(f'{p}\t{rc}\n' for p,rc in results))
    return int(any(rc for _,rc in results))

def main():
    p = ArgumentParser(description='Verify and reproduce the consolidated conference research dossier.')
    p.add_argument('mode', choices=['verify','certify','build','experiments','lift'])
    p.add_argument('--output', type=Path, help='New directory outside the dossier for logs and generated PDFs.')
    p.add_argument('--timeout',type=int,default=180,help='Maximum seconds per command.')
    args = p.parse_args()
    if args.mode == 'verify':
        return verify()
    if args.output is None:
        p.error('--output is required for this mode')
    output = args.output.resolve()
    if output == ROOT or ROOT in output.parents:
        p.error('Choose an output directory outside the release, to preserve the manifest.')
    output.mkdir(parents=True,exist_ok=False)
    if args.mode == 'build':
        return rebuild(output,args.timeout)
    return replay({'certify':CHECKS,'experiments':EXPERIMENTS,'lift':('04_foundations/lift.py',)}[args.mode],output,args.timeout)

if __name__ == '__main__':
    raise SystemExit(main())
