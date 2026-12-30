"""Build MBMGEMP.DLL headless (Borland C++ 3.1 BCC, TLINK 5.1).

    python3 build/whole-dll/build.py                 pure C, no assembler -> ./MBMGEMP.DLL
    python3 build/whole-dll/build.py --author-asm    keeps the author's 8 asm lines in SECURE.C
                                                     -> ./author-asm/MBMGEMP.DLL

Exits 0 only if every object compiled, TLINK returned 0 without errors and the DLL exists.
Run compare.py (same option) afterwards for the comparison with the original.
"""
import sys
import dos, prepare

asm = '--author-asm' in sys.argv
W = prepare.HERE / 'author-asm' if asm else prepare.HERE
W.mkdir(exist_ok=True)
for pat in ('*.OBJ', '*.LOG', '*.MCV', '*.MAP', '*.DLL', 'LINK.RC', 'INC/*.H'):
    for stale in W.glob(pat): stale.unlink()
prepare.main(W, asm)
rc = dos.run(W, 'RUN.BAT', 600)
read = lambda n: (W / n).read_text('cp437', 'replace') if (W / n).exists() else ''
bad = 0
for o in prepare.OBJECTS:
    lines = read(o + '.LOG').splitlines()
    errs = [l for l in lines if l.startswith(('Error', 'Fatal'))]
    obj = (W / (o + '.OBJ')).exists()
    bad += bool(errs or not obj)
    print(f'{o}: {len(errs)} errors, {sum(l.startswith("Warning") for l in lines)} warnings, object {"made" if obj else "MISSING"}')
    for l in errs[:10]: print('   ', l)
link = [l for l in read('LINK.LOG').splitlines() if l.strip()]
code = read('LINK.RC').strip() or '?'
print(f'dosbox exit {rc}; TLINK exit {code}')
for l in link[:40]: print('   ', l)
ok = rc == 0 and code == '0' and not bad and not any(l.startswith(('Error', 'Fatal')) for l in link) and (W / 'MBMGEMP.DLL').exists()
sys.exit(0 if ok else 1)
