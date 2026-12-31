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
the `byte-exact` branch build harness                 # build & verify all targets (DOS, NT, utils)
the `byte-exact` branch build harness --target dos    # DOS only (or BUILD_TARGET=dos)
the `byte-exact` branch build harness --target nt     # NT only  (or BUILD_TARGET=nt)
the `byte-exact` branch build harness --target utils  # support utilities only
```

Original per-target handoff and recovery notes are preserved in `dos/`, `nt/`, `utils/`, or `docs/`.

## Known Original Bugs & DOS/NT Notes

> Preserved verbatim to maintain byte-exactness (`cmp -s` exit 0) against the original binary.

- **DOS vs. NT Audit Notes:**
  - **Elwynor 3.4 regressions (`GE-OB4`/`05`/`11`/`16`):** NT 3.4 has cash wrap and signed purchase comparison; Cybertron setup defect hangs DOS channel & terminates NT host; 3.4 DOS build hangs stock host at load.
  - **Layout:** Mail, planet, ship, and player DB layouts differ between 3.2e DOS and 3.4 NT.
- **Upstream GitHub Release:** `main` is based directly on [`bsimser/ge`](https://github.com/bsimser/ge) (MIT License); byte-exact 3.2e baseline preserved on branch `byte-exact` (tag `byte-exact-3.2e`).
