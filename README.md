# Galactic Empire

It is 3250 in the standard year, 975 years since man has developed inter-planetary space navigation. Galactic Empire (GE) is a space exploration and conquest module for Worldgroup BBS systems written in C.

## History

Galactic Empire was written by [Mike Murdock](https://github.com/mmurdock58) and originally released under the [GNU General Public License (GPLv2)](https://www.gnu.org/licenses/old-licenses/gpl-2.0.en.html) in 2002. 

A [SourceForge](https://sourceforge.net/) [project](https://sourceforge.net/projects/gnu-ge/) was setup in 2002 to house the GPLv2 version then moved to [GitHub](https://github.com/) in 2016.

The code was ported by [Bil Simser](https://github.com/bsimser) to Borland 5.01, Visual C++ 6, and the free Borland compiler after the Major BBS version was released by Mike. A port was underway to get GE running on World Group 3.2 but never completed.

## License

Galactic Empire is free software licensed under the [MIT License](https://opensource.org/licenses/MIT).

---

## RetroReverse Fork Notes & Changes

# Galactic Empire (Official Open-Source, MIT License) (`MBMGEMP.DLL`)

Unified MajorBBS / Worldgroup source repository (DOS + NT + support utilities).

## Status Summary

| Field | Value |
|---|---|
| **Module / Game** | Galactic Empire (Official Open-Source, MIT License) |
| **DLL / Binary ID(s)** | `MBMGEMP.DLL` |
| **Version(s)** | 3.2e (DOS), 3.2e-NT (Worldgroup 3.x NT port) |
| **DOS Platform** | Yes (BC++ 3.1 NE16) |
| **NT Platform** | Yes (BC++ 5.0 Win32 PE32, `nt/build.py` + `nt/BUILD.BAT`) |
| **DOS Byte-Exact** | Whole-DLL Exact (`--author-asm` with author's 8 inline asm lines in `SECURE.C`, `cmp -s` exit 0) |
| **NT Byte-Exact** | N/A (new Worldgroup 3.x NT port from official MIT source) |
| **Humanization** | Official Source (no humanization needed) |
| **Source Unification** | `main` based directly on official [`bsimser/ge`](https://github.com/bsimser/ge) (MIT License); byte-exact 3.2e DOS build preserved on branch/tag `byte-exact` / `byte-exact-3.2e`; Worldgroup 3.x NT port in `nt/` |
| **Support Utilities** | None |

## Build & Verification

### Worldgroup 3.x NT (`MBMGEMP.DLL` + `.MCV` catalogs)

Cross-platform build (Linux + Wine + Borland C++ 5.0 + Worldgroup 3.x NT SDK):
```bash
RETRO_WORKSPACE=/path/to/workspace python3 nt/build.py
```
Environment variables (optional overrides): `BC5`, `WG3_INC`, `WG3_LIB`, `WGSMSX`.

Native Windows build (Borland C++ 5.0 + Worldgroup 3.x NT SDK):
```bat
cd nt
set BC5=C:\BC5
set WGDEV=C:\WGDEV
BUILD.BAT
```

### Worldgroup 3.x NT Port Notes

- **Btrieve on-disk layout parity:** All on-disk Btrieve record and key structures (`WARUSR`, `WARSHP`, `GALSECT`, `GALPLNT`, `GALWORM`, `PKEY`, `SHPKEY`, `struct message`) use explicit 16-bit integer widths (`GE_INT16`/`GE_UINT16`) and 1-byte packing (`#pragma option -a1`) on `GCWINNT`, verified by compile-time `sizeof`/`offsetof` checks in `nt/wg3_compat.c` against the original `MBMGE*.DAT` headers.
- **256-line & flat-memory safety:** Replaced 16-bit Phar Lap `pltile`/`MK_FP` tiled selector arithmetic (`warusroff`/`warshpoff`) with flat `alcmem()` arrays, replaced direct `user[n]` array indexing with `usroff(n)->`, and enlarged `update_scantab`'s `lettab` buffer to 512 entries.
- **Worldgroup 3.x APIs:** `nt/wg3_compat.c` maps MajorBBS 6.2 Btrieve calls to DFA (`dfa*`), bridges `sendmsg()` to `GALME.DLL` (`gmeSendMsg`), and provides an open-source MIT `sec_opnbtv()` wrapper (replacing 16-bit DOS `INT 0x7B` `SECURE.C`).

### DOS 3.2e Byte-Exact Build

The byte-exact 3.2e DOS build is preserved on branch `byte-exact` (tag `byte-exact-3.2e`).

## Known Original Bugs & DOS/NT Notes

> Preserved verbatim to maintain byte-exactness (`cmp -s` exit 0) against the original binary.

- **DOS vs. NT Audit Notes:**
  - **Elwynor 3.4 regressions (`GE-OB4`/`05`/`11`/`16`):** NT 3.4 has cash wrap and signed purchase comparison; Cybertron setup defect hangs DOS channel & terminates NT host; 3.4 DOS build hangs stock host at load.
  - **Layout:** Mail, planet, ship, and player DB layouts differ between 3.2e DOS and 3.4 NT.
- **Upstream GitHub Release:** `main` is based directly on [`bsimser/ge`](https://github.com/bsimser/ge) (MIT License); byte-exact 3.2e baseline preserved on branch `byte-exact` (tag `byte-exact-3.2e`).
