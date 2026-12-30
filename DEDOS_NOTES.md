# Galactic Empire (Official Open-Source, MIT License) (`MBMGEMP.DLL`)

Unified MajorBBS / Worldgroup source repository (DOS + NT + support utilities).

## Status Summary

| Field | Value |
|---|---|
| **Module / Game** | Galactic Empire (Official Open-Source, MIT License) |
| **DLL / Binary ID(s)** | `MBMGEMP.DLL` |
| **Version(s)** | 3.2e (DOS) |
| **DOS Platform** | Yes (BC++ 3.1 NE16) |
| **NT Platform** | No |
| **DOS Byte-Exact** | Whole-DLL Exact (`--author-asm` with author's 8 inline asm lines in `SECURE.C`, `cmp -s` exit 0) |
| **NT Byte-Exact** | N/A |
| **Humanization** | Official Source (no humanization needed) |
| **Source Unification** | `main` based directly on official [`bsimser/ge`](https://github.com/bsimser/ge) (MIT License); byte-exact 3.2e DOS build preserved on branch/tag `byte-exact` / `byte-exact-3.2e` |
| **Support Utilities** | None |

## Build & Verification

```bash
python3 build.py                 # build & verify all targets (DOS, NT, utils)
python3 build.py --target dos    # DOS only (or BUILD_TARGET=dos)
python3 build.py --target nt     # NT only  (or BUILD_TARGET=nt)
python3 build.py --target utils  # support utilities only
```

Original per-target handoff and recovery notes are preserved in `dos/`, `nt/`, `utils/`, or `docs/`.

## Known Original Bugs & DOS/NT Divergences (For Future Light-Patch Pass)

> Kept verbatim in this repository to preserve byte-exactness (`cmp -s` exit 0). Planned for cleanup in a future light-patch branch.

- **Obsidian DOS vs. NT Audit Findings (P0/P1/P2):**
  - **Elwynor 3.4 regressions (`GE-OB4`/`05`/`11`/`16`):** NT 3.4 has cash wrap and signed purchase comparison; Cybertron setup defect hangs DOS channel & terminates NT host; 3.4 DOS build hangs stock host at load.
  - **Layout:** Mail, planet, ship, and player DB layouts differ between 3.2e DOS and 3.4 NT.
- **Upstream GitHub Release:** `main` is based directly on [`bsimser/ge`](https://github.com/bsimser/ge) (MIT License); byte-exact 3.2e baseline preserved on branch `byte-exact` (tag `byte-exact-3.2e`).

