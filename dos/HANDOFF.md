# Galactic Empire DOS 3.2e / build/whole-dll — HANDOFF (2026-12-22)

**Status: one decision open. Byte-exact and ZERO_ASM cannot both hold for this DLL.**
The author's own `SECURE.C` has 8 inline `asm` lines in two small functions, and they are in the shipped DLL.

| Build | asm | `cmp -s` | Bytes | SHA-256 |
|---|---|---|---|---|
| Reference | | | 238,240 | `dc594d0737fc53f338e5c7d31d7d233134c6f383d6d0c627d2fc51ea20b9a5fc` |
| `build.py` (default): `MBMGEMP.DLL` | none | **1 (differs)** | 238,240 | `a4d9050f9940a23ba0aa31d0516b9b6fecc226d98a49b9caeac734ec739bd3e2` |
| `build.py --author-asm`: `author-asm/MBMGEMP.DLL` | the author's 8 lines | **0 (identical)** | 238,240 | `dc594d07...` (same as reference) |

## Build

    cd reconstructions/forgejo-staging/Galactic_Empire/build/whole-dll
    python3 build.py  && python3 compare.py                              # pure C
    python3 build.py --author-asm && python3 compare.py --author-asm     # identical; compare exits 0

## NE segments

- `--author-asm`: header and NE tables 0 differing; 28 of 28 segments 0 differing; relocation sets equal.
- Default: 27 of 28 segments 0 differing, relocation sets equal. Segment 8 (GELIB + SECURE) is 4,723 bytes
  instead of 4,715; 31 bytes differ (23 changed, 8 extra), all in the last 25 original bytes (`DosBlockIntr`, `DosUnblockIntr`), and
  3 relocations move with them. In the file 1,009 bytes differ: 2 in the header (segment size), those 31,
  and the segment's relocation table, which now starts 8 bytes later.
- Both: names, entries (235) and modules equal. 8 objects, 0 errors, 8 warnings; TLINK 0 errors.

Why C cannot match: the shipped code is `in al,21h` / `out 21h,al` (`E4 21`, `E6 21`). BCC 3.1's port functions
always load DX first (`BA 21 00 EC`); seven option sets and several C forms gave no other code.
The C version (`disable`, `inportb`, `outportb`, `enable`) does the same port operations in the same order.

## Reference

`~/agent/wgmod/wg312-recovery/registration-reconciliation/source-gemp2/Ge32e_OpenSource/GE/REL/MBMGEMP.DLL`,
which the author shipped with this source (1994-08-03). `prepare.py` stops if its hash changes. A second 3.2e
DLL (`09a817b8...`, the archive "Galactic Empire 3.2e DOS.zip") differs from it in 5 bytes: `SEED` reads
`00000000`, not `10094056`. `SRC/GEMAIN.H` has `10094056`, so `dc594d07...` is the one this source makes.

## Source repairs

`GECYBS`, `GEDROIDS`, `GEPLANET` and `GELIB` compile straight from `SRC/`. The others do not reproduce the DLL as
published (`SECURE.C` does not compile at all), so `prepare.py` writes repaired copies here. `SRC/` is unchanged.
Each repair is listed in `prepare.py` with its exact match count.

| File | Published | Repaired |
|---|---|---|
| GEMAIN.C (1 line), GEFUNCS.C (2), GECMDS.C (6) | control characters in strings turned into `.` | `\f`, `\033` |
| SECURE.C | operators split (`! =`, `=  =`, `+ =`); blanks added in two messages | rejoined; blanks removed |
| SECURE.C | no definition of `secure` (TLINK: undefined symbol) | `struct secure *secure;` before `fbuf` |
| SECURE.H | `key[UIDSIZ]` | `key[60]`, as in `GEMAIN.H` |
| SECURE.C, default build only | 8 `asm` lines | the C calls above |

`GEDROIDS` uses `INCDRD/MBMGEMSG.H`, which lowers the 20 droid message numbers by 96. The shipped object was stale:
`MBMGEMP.MAK` does not list `gedroids.obj`. 96 is the size of the message blocks `CYB8` to `CYBD` (6 x 16), which
probably were added later; no message file of that age was found. So the original DLL sends the wrong
messages for droids, and this build reproduces that.

## Data

No separate data units: the source already holds its data as typed C, and each object's strings must be compiled with
its code to keep the layout. No hex or byte-dump arrays, and no post-link step. Segments 1 and 17-28 (start-up,
MATHH, group, stack) come from the Phar Lap and Borland libraries.

## Toolchain

`research/mbbs-62-td/toolchain`: BC31 (BCC 3.1, TLINK 5.1, MATHH), RUN286 (C0PHDLL, FPDMY, PHAPI) and the Major BBS 6.21
kit (headers, GALIMP, MSGIMP, GSBLIMP, MATHDEF.DEF, MAKDLL.CFG, BBSMSX for the message headers).

## Files

`prepare.py` writes the inputs, `dos.py` runs DOSBox, `build.py` drives both, `compare.py` and `ne.py` compare.
The rest is generated. `.gitignore` does not cover the generated `*.MSG`, `*.MCV`, `INC*/` and `xdg-*/`.

## Remaining

Decide whether the author's 8 lines are acceptable. If so, `--author-asm` is the finished result.
Not run in a BBS. Not committed. `SRC/`, the reference DLL and the toolchain were only read.
