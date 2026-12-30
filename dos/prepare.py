"""Write the build inputs for MBMGEMP.DLL into a work directory.

Four C files compile straight from ../../SRC (mounted as M:).  GEMAIN.C, GEFUNCS.C, GECMDS.C and SECURE.C/.H
were damaged when the source was published, so repaired copies are written here; SRC is never changed.
Every repair is listed below and must match exactly the stated number of times.

Compiler options are the Major BBS 6.21 developer kit's SRC/MAKDLL.CFG less its -n (output directory);
object order and library order are those of SRC/MBMGEMP.LNK.
"""
import re
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / 'mbmgemp'
DEDOS = Path.home().joinpath('agent/dedos')
KIT = DEDOS / 'research/mbbs-62-td/toolchain/kit'
# release 3.2e as shipped by the author inside Ge32e_OpenSource.zip (GE/REL, 1994-08-03)
DLL = Path.home().joinpath('agent/wgmod/wg312-recovery/registration-reconciliation/source-gemp2/'
           'Ge32e_OpenSource/GE/REL/MBMGEMP.DLL')
SHA = 'dc594d0737fc53f338e5c7d31d7d233134c6f383d6d0c627d2fc51ea20b9a5fc'
OBJECTS = 'GEMAIN GEFUNCS GECMDS GECYBS GEDROIDS GEPLANET GELIB SECURE'.split()
MSGS = 'MBMGEMSG MBMGEHLP MBMGESHP'.split()

# (regular expression, replacement, number of matches)
REPAIRS = {
    # control characters inside string literals were published as '.'
    'GEMAIN.C': [(r'prf\("\."\)', r'prf("\\f")', 1)],
    'GEFUNCS.C': [(r'\.(?=\[1;3[46]m|\[1;0m)', r'\\033', 4)],
    'GECMDS.C': [(r'\.(?=\[3[137]m)', r'\\033', 8), (r'"\.(?=\[0;0H|\[2J)', r'"\\033', 2)],
    # a formatter put blanks round '=' and after ',': operators were split and two messages changed
    'SECURE.C': [(r'! += +', '!= ', 9), (r' *= += +', ' == ', 4), (r'\+ = ', '+= ', 1),
                 (r'\(rv = %d,  %d bytes\)', '(rv=%d, %d bytes)', 1), ('first,  before', 'first, before', 1),
                 # the definition of `secure` (declared extern in both headers) is missing
                 (r'(?m)^char \*fbuf;$', 'struct secure *secure;\nchar *fbuf;', 1)],
    # GEMAIN.H declares the same structure with key[60], and SECURE.C was compiled with that
    'SECURE.H': [(r'char key\[UIDSIZ\];', 'char key[60];', 1)],
}

# The author's inline assembler, and the same operations in C
ASM = r'(?s)asm  cli\n.*?asm  out  0x21, al\n(?=\})(.*?)asm  mov  ax, oldimsk\n.*?asm  sti\n'
PURE_C = ('disable();\noldimsk = inportb(0x21);\noutportb(0x21, 0xFF);\n'
          r'\1outportb(0x21, oldimsk);' '\nenable();\n')

# The shipped GEDROIDS object is older than the rest of the DLL: MBMGEMP.MAK does not list gedroids.obj, so
# MAKE did not rebuild it when 96 messages were added ahead of the droid ones (= CYB8M1 to CYBDM16, 6 x 16).
DROID_IDS = [(f'DRDMSG{i}', n) for i, n in zip(range(1, 6), range(938, 943))] + \
            [(f'DRDHLP{i}', n) for i, n in zip(range(1, 6), range(943, 948))] + \
            [(f'DRDMSG{i}', n) for i, n in zip(range(6, 16), range(948, 958))] + \
            [(f'DRDHLP{i}', n) for i, n in zip(range(11, 16), range(958, 963))]


def put(path, text):
    path.write_bytes(text.replace('\r\n', '\n').replace('\n', '\r\n').encode('latin1'))


def repaired(name, author_asm):
    s = (SRC / name).read_text('latin1')
    edits = list(REPAIRS[name])
    if name == 'SECURE.C' and not author_asm: edits.append((ASM, PURE_C, 1))
    for pat, new, want in edits:
        s, n = re.subn(pat, new, s)
        assert n == want, f'{name}: {pat!r} matched {n} times, expected {want}'
    return s


def main(work=HERE, author_asm=False):
    got = sha256(DLL.read_bytes()).hexdigest()
    assert got == SHA, f'reference DLL is {got}'
    for d in ('INC', 'INCDRD'): (work / d).mkdir(parents=True, exist_ok=True)
    for m in MSGS: put(work / f'{m}.MSG', (SRC / f'{m}.MSG').read_text('latin1'))
    for name in REPAIRS: put(work / name, repaired(name, author_asm))
    put(work / 'INCDRD/MBMGEMSG.H',
        '/* MBMGEMSG.H for GEDROIDS.C only: the droid message numbers its shipped object was compiled with */\n\n'
        '#include "inc\\mbmgemsg.h"\n\n' + ''.join(f'#undef  {k}\n#define {k:9} {v}\n' for k, v in DROID_IDS))
    cfg = (KIT / 'SRC/MAKDLL.CFG').read_text('ascii').splitlines()
    put(work / 'MAKDLL.CFG', ''.join(' '.join(w for w in l.split() if not w.startswith('-n\\')) + '\n' for l in cfg if l.strip()))
    inc = 'inc;m:\\;p:\\inc;k:\\src;b:\\include\n-Lb:\\lib\n'
    put(work / 'INC.CFG', '-I' + inc)
    put(work / 'DRD.CFG', '-Iincdrd;' + inc)
    put(work / 'BUILD.LNK', 'p:\\bc3\\lib\\c0phdll p:\\bc3\\lib\\fpdmy +\n' + ' +\n'.join(OBJECTS) +
        '\nMBMGEMP.DLL\nMBMGEMP.MAP\n'
        'p:\\bc3\\lib\\phapi k:\\dlib\\galimp k:\\dlib\\msgimp k:\\dlib\\gsblimp b:\\lib\\mathh /Twd /s /n\nk:\\dlib\\mathdef\n')
    bat = ['@echo off', 'path b:\\bin;p:\\bin;k:\\'] + [f'k:\\bbsmsx {m} -OINC' for m in MSGS]
    for o in OBJECTS:
        where = '' if o + '.C' in REPAIRS else 'm:\\'
        bat.append(f'b:\\bin\\bcc @MAKDLL.CFG @{"DRD" if o == "GEDROIDS" else "INC"}.CFG {where}{o}.C > {o}.LOG')
    bat += ['b:\\bin\\tlink @BUILD.LNK > LINK.LOG', 'if errorlevel 1 goto failed', 'echo 0 > LINK.RC', 'goto done',
            ':failed', 'echo 1 > LINK.RC', ':done', 'exit']
    put(work / 'RUN.BAT', '\n'.join(bat) + '\n')


if __name__ == '__main__':
    main()
