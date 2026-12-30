# Galactic Empire (MBMGEMP.DLL) — Provenance & Source Notes

- **Provenance:** Official source code (not a binary reconstruction)
- **Compiler / SDK:** Borland C++ 3.1 / Major BBS 6.x SDK (`MBMGEMP.MAK`)
- **Build Configuration:** Major BBS 6.x DLL rules (`ctdll` / `ltdll`, `galimp.lib`, `gsblimp.lib`, `phapi.lib`)

## Source Origin

Official Galactic Empire (`mbmgemp`) C source release. Includes all core C modules (`GEMAIN.C`, `GECMDS.C`, `GEFUNCS.C`, `GECYBS.C`, `GEDROIDS.C`, `GEPLANET.C`, `GELIB.C`, `MBMGEGRF.C`, `GESAMPLE.C`, `SECURE.C`), headers (`GEMAIN.H`, `GEGLOBAL.H`, `GEPROTO.H`, `SECURE.H`), message files (`MBMGEMSG.MSG`, `MBMGEHLP.MSG`, `MBMGESHP.MSG`), `MBMGEMP.MAK`, `MBMGEMP.LNK`, `MBMGEMP.MDF`, documentation, and Btrieve `.BCR` / template data files.

## Packaging Notes

- All original source files, headers, message files (`.MSG`), Makefiles, linker scripts, and module definitions are preserved under `SRC/`.
- Temporary build outputs (`.OBJ`, `.MAP`, `.EXE`, `.DLL`, `.LIB`), compiled binaries, and local scratch files have been excluded.
- Checksums of all files in `SRC/` are recorded in `SHA256.TXT`.
