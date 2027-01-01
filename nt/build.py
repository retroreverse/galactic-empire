#!/usr/bin/env python3
"""Cross-platform Worldgroup 3.x NT build (MBMGEMP.DLL + .MCV catalogs) using Borland C++ 5.0."""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = ROOT / 'mbmgemp'
OBJ = HERE / 'obj'
OUT = HERE / 'out'
PREFIX = HERE / '.wine'

WORKSPACE = Path(os.environ.get('RETRO_WORKSPACE', '.'))
BC5 = Path(os.environ.get('BC5', str(WORKSPACE / 'research/nt-gsbl/toolchain/BC5')))
WG3_INC = Path(os.environ.get('WG3_INC', str(WORKSPACE / 'reconstructions/unified-mbbs-repos/global-chatter/nt/vendor/inc')))
WG3_LIB = Path(os.environ.get('WG3_LIB', str(WORKSPACE / 'research/elwynor-rebuilds/ezeglobs/build/nt-sdk')))
WGSMSX = Path(os.environ.get('WGSMSX', str(WORKSPACE / 'research/wg313-nt/ref/wg31nt/Program/WGSMSX.exe')))

DLL_NAME = 'MBMGEMP.DLL'
DEF_NAME = 'MBMGEMP.DEF'
MSG_FILES = ['MBMGEMSG.MSG', 'MBMGEHLP.MSG', 'MBMGESHP.MSG']
SOURCES = [
    'GEMAIN.C',
    'GEFUNCS.C',
    'GECMDS.C',
    'GECYBS.C',
    'GEDROIDS.C',
    'GEPLANET.C',
    'GELIB.C',
]
CFLAGS = [
    '-c', '-3', '-Od', '-k-', '-a4', '-WM', '-D_RTLDLL', '-K', '-w-',
    '-DGCWINNT', '-DPHARLAP',
    '-Dbtvblk=dfablk', '-DBTVFILE=DFAFILE',
    '-Dfar=', '-D_far=', '-D__far=', '-Dnear=', '-Dhuge=',
]


def win(path: Path) -> str:
    return 'Z:' + str(path.resolve()).replace('/', '\\')


def wine_env() -> dict:
    return dict(
        os.environ,
        DISPLAY='',
        SDL_VIDEODRIVER='dummy',
        SDL_AUDIODRIVER='dummy',
        WINEDEBUG='-all',
        WINEDLLOVERRIDES='winemenubuilder.exe=d;winedbg.exe=d',
        TZ='UTC',
        WINEPREFIX=str(PREFIX),
        TMP=win(OBJ),
        TEMP=win(OBJ),
    )


def run_wine(cmd, log_path: Path, cwd: Path, env: dict) -> None:
    with log_path.open('wb') as logf:
        proc = subprocess.run(
            ['timeout', '60'] + [str(c) for c in cmd],
            cwd=cwd,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=logf,
            stderr=subprocess.STDOUT,
            timeout=90,
        )
    text = log_path.read_bytes().decode('latin1', errors='replace')
    if proc.returncode != 0 or re.search(r'^\s*(Error|Fatal)\b', text, re.M):
        raise SystemExit(f'{log_path.name}: exit {proc.returncode}\n{text[-4000:]}')


def stop_wineserver(env: dict) -> None:
    subprocess.run(['wineserver', '-k'], env=env, stderr=subprocess.DEVNULL)
    try:
        subprocess.run(['wineserver', '-w'], env=env, stderr=subprocess.DEVNULL, timeout=30)
    except subprocess.TimeoutExpired:
        pass


def main() -> int:
    for d in (OBJ, OUT):
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)

    env = wine_env()
    try:
        if not (PREFIX / 'system.reg').exists():
            PREFIX.mkdir(parents=True, exist_ok=True)
            run_wine(['wineboot', '-u'], OBJ / 'WINEBOOT.LOG', HERE, env)

        # 1. Compile .MSG catalogs into .H headers (for BCC32) and .MCV binaries (for WG3 NT)
        for msg in MSG_FILES:
            stem = Path(msg).stem
            dst_msg = OBJ / msg
            # Ensure CRLF for WGSMSX.EXE
            data = (SRC / msg).read_bytes().replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
            dst_msg.write_bytes(data)
            run_wine(['wine', WGSMSX, stem], OBJ / f'WGSMSX_{stem}.LOG', OBJ, env)
            mcv = next((p for p in (OBJ / f'{stem}.MCV', OBJ / f'{stem}.mcv') if p.exists()), None)
            hdr = next((p for p in (OBJ / f'{stem}.H', OBJ / f'{stem}.h') if p.exists()), None)
            if mcv is None or hdr is None:
                raise SystemExit(f'WGSMSX did not generate {stem}.MCV / {stem}.H')
            shutil.copy2(mcv, OUT / f'{stem}.MCV')

        # 2. Compile C sources
        inc_dirs = [HERE, OBJ, SRC, WG3_INC, BC5 / 'INCLUDE']
        src_paths = [SRC / s for s in SOURCES] + [HERE / 'wg3_compat.c']
        bcc_rsp = OBJ / 'BCC32.RSP'
        bcc_rsp.write_text(
            ' '.join(CFLAGS)
            + ' -I' + ';'.join(map(win, inc_dirs))
            + ' -n' + win(OBJ) + '\n'
            + '\n'.join(map(win, src_paths)) + '\n'
        )
        run_wine(['wine', BC5 / 'BIN/BCC32.EXE', '@' + win(bcc_rsp)], OBJ / 'BCC32.LOG', OBJ, env)

        # 3. Link MBMGEMP.DLL
        libs = [
            BC5 / 'LIB/CW32MTI.LIB',
            BC5 / 'LIB/IMPORT32.LIB',
            WG3_LIB / 'wgserver.lib',
            WG3_LIB / 'galgsbl.lib',
            WG3_LIB / 'galme.lib',
        ]
        objs = (
            [BC5 / 'LIB/C0D32.OBJ']
            + [OBJ / (Path(s).stem + '.OBJ') for s in SOURCES]
            + [OBJ / 'wg3_compat.obj']
        )
        out_dll = OUT / DLL_NAME
        out_map = OUT / (Path(DLL_NAME).stem + '.MAP')
        def_path = HERE / DEF_NAME
        link_rsp = OBJ / 'LINK.RSP'
        link_rsp.write_text(
            '-V3.10 -Tpd -ap -c -m -s -L' + win(BC5 / 'LIB') + ' '
            + '+'.join(map(win, objs)) + ','
            + win(out_dll) + ','
            + win(out_map) + ','
            + '+'.join(map(win, libs)) + ','
            + win(def_path) + '\n'
        )
        run_wine(['wine', BC5 / 'BIN/TLINK32.EXE', '@' + win(link_rsp)], OBJ / 'TLINK32.LOG', OBJ, env)
    finally:
        stop_wineserver(env)

    if not out_dll.exists():
        raise SystemExit(f'Expected output DLL not found: {out_dll}')
    print(f'BUILT NT DLL: {out_dll} ({out_dll.stat().st_size} bytes)')
    for msg in MSG_FILES:
        mcv = OUT / (Path(msg).stem + '.MCV')
        print(f'BUILT MCV: {mcv} ({mcv.stat().st_size} bytes)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
