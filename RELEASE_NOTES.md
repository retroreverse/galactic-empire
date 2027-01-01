# Galactic Empire 3.2e — Worldgroup 3.x NT Port Release Notes

Drop-in Worldgroup 3.x NT sysop package for **Galactic Empire (`MBMGEMP.DLL`)**, built from the official MIT-licensed source (`bsimser/ge` / Michael B. Murdock) using Borland C++ 5.0 (`BCC32` / `TLINK32`) and Worldgroup 3.x NT `WGSMSX.EXE`.

## Changelog (3.2e DOS -> 3.2e-NT)

- **Native 32-bit Win32 PE32 build (`MBMGEMP.DLL`)**: Exports `_init__galemp` (`@1`) and links cleanly against `WGSERVER.EXE`, `GALGSBL.DLL`, `GALME.DLL`, `CW3220MT.DLL`, and `KERNEL32.DLL`.
- **Exact on-disk Btrieve record & key compatibility**: Preserved exact 1-byte packed DOS Btrieve record layouts and 16-bit key fields (`WARUSR`, `WARSHP`, `GALSECT`, `GALPLNT`, `GALWORM`, `PKEY`, `SHPKEY`, and 216-byte `struct message` for `MBMGEMAL.DAT`) with compile-time `sizeof`/`offsetof` assertions in `nt/wg3_compat.c`.
- **256-line & flat-memory safety**: Replaced 16-bit Phar Lap `pltile`/`MK_FP` tiled selector allocations (`warusroff`/`warshpoff`) with flat 32-bit `alcmem()` tables, replaced direct `user[n]` array indexing with `usroff(n)->`, and expanded `update_scantab`'s `lettab` buffer to 512 slots.
- **Worldgroup 3.x NT API bridges**: Mapped MajorBBS 6.2 Btrieve functions to Worldgroup 3.x DFA (`dfa*`), bridged `sendmsg()` to `GALME.DLL` (`gmeSendMsg`), and replaced the 16-bit DOS `INT 0x7B` registration wrapper (`SECURE.C`) with a clean open-source MIT `sec_opnbtv()` wrapper.
- **Freshly compiled `.MCV` message catalogs**: Compiled `MBMGEMSG.MCV`, `MBMGEHLP.MCV`, and `MBMGESHP.MCV` from the original `.MSG` sources using Worldgroup 3.x NT `WGSMSX.EXE`.

## Built-vs-Copied Asset Manifest

| File | Origin | Notes |
|---|---|---|
| `MBMGEMP.DLL` | **Built** | Freshly compiled 32-bit Win32 PE32 DLL (`BCC32` + `TLINK32`) |
| `MBMGEMSG.MCV` | **Built** | Freshly compiled from `MBMGEMSG.MSG` via `WGSMSX.EXE` |
| `MBMGEHLP.MCV` | **Built** | Freshly compiled from `MBMGEHLP.MSG` via `WGSMSX.EXE` |
| `MBMGESHP.MCV` | **Built** | Freshly compiled from `MBMGESHP.MSG` via `WGSMSX.EXE` |
| `MBMGEMSG.MSG` | **Copied** | Original 3.2e message source (CRLF) |
| `MBMGEHLP.MSG` | **Copied** | Original 3.2e help message source (CRLF) |
| `MBMGESHP.MSG` | **Copied** | Original 3.2e ship class catalog source (CRLF) |
| `MBMGEMP.MDF` | **Copied** | Original 3.2e Module Definition File |
| `MBMGEMNU.TXT` | **Copied** | Original 3.2e menu text file |
| `MBMGEPLT.DAT`, `MBMGEPLT.NEW` | **Copied** | Original 3.2e virgin planet/sector Btrieve database |
| `MBMGEUSR.DAT`, `MBMGEUSR.NEW` | **Copied** | Original 3.2e virgin user Btrieve database |
| `MBMGESHP.DAT`, `MBMGESHP.NEW` | **Copied** | Original 3.2e virgin ship Btrieve database |
| `MBMGEMAL.DAT`, `MBMGEMAL.NEW` | **Copied** | Original 3.2e virgin mail Btrieve database |
| `MBMGETEA.DAT`, `MBMGETEA.NEW` | **Copied** | Original 3.2e default team table |
| `MBMGEMP.DOC`, `GEINST.DOC`, `GEREADME.DOC` | **Copied** | Original 3.2e documentation |
| `RELEASE_NOTES.md` | **Built** | This release notes & manifest file |

## Installation

1. Copy all files from this archive into your Worldgroup 3.x NT server directory (e.g. `C:\WGSERV\`).
2. Add `MBMGEMP` via Worldgroup Configuration / Module setup (`MBMGEMP.MDF`).
3. Restart the Worldgroup server.
