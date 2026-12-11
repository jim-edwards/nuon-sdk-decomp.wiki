# Games

Which SDK each commercial NUON game was built with, judged from what the
SDK left inside its program: version strings, the `crt0` CVS tags, and
which library members match a library we have byte for byte.

## Overview

```mermaid
flowchart LR
    subgraph pre["Before SDK 0.84"]
        t3k["Tempest 3000<br/>NISE 1.4"]
        ff["Freefall 3050 A.D.<br/>NISE 1.41"]
        mr["Merlin Racing<br/>NISE 1.41"]
    end
    subgraph pre85["Before SDK 0.85"]
        bal["Ballistic<br/>NISE 1.01"]
        cs["Crayon Shin-chan 3<br/>NISE 1.02"]
        nt["The Next Tetris<br/>(Toshiba sampler)"]
    end
    subgraph may["May 2001 build"]
        sixl["Space Invaders XL<br/>NISE 1.54"]
        is3["Iron Soldier 3<br/>NISE 1.54"]
    end
    pre ~~~ pre85 ~~~ may

    classDef rec fill:#dafbe1,stroke:#1a7f37,color:#1f2328
    class sixl,is3 rec
```

Before 0.84: NISE older than 1.51 and no `crt0` tags. Before 0.85: no
`crt0` tags. Green: a decompilation project rebuilds the game byte for
byte (see below).

## The evidence

| Game | NISE | `crt0` tags | Library code matching our SDKs | Symbols | Likely SDK |
|---|---|---|---|---|---|
| Tempest 3000 | 1.4 | none | libmml2d: 2 of 13 members | stripped | before 0.84 |
| Freefall 3050 A.D. | 1.41 | none | libmml2d 2 of 13, libmgl 0 of 2; a `Nov 20 2000` date string | stripped | before 0.84 |
| Merlin Racing | 1.41 | none | libm3dl 35 of 38, libmutil 3 of 3 | stripped | before 0.84 |
| Ballistic | 1.01 | none | libm3dl 18 of 21 | stripped, packed | before 0.85 |
| Crayon Shin-chan 3 (Korea) | 1.02 | none | libm3dl 20 of 21 | stripped | before 0.85 |
| The Next Tetris (Toshiba sampler) | — | none | libmltxt 10 of 10, libmml2d 0 of 7 | stripped | before 0.85 |
| Space Invaders XL | 1.54 | crtcore 1.24, c_patches 1.12.2.5, patch.s 1.24.2.6 | most of libc, libgcc, libm3dl, libmutil | **full** | May 2001 build |
| Iron Soldier 3 | 1.54 | crtcore 1.24, c_patches 1.12.2.5, patch.s 1.27 | libc, libgcc, libm | stripped, packed | May 2001 build |

How to read it:

- **`crt0` tags** appeared in SDK 0.85 (March 2001): its notes say
  `crt0.o` "includes cvs tag information". A program without them was
  built with an earlier SDK.
- **NISE** 1.51 shipped with 0.84 (December 2000). A game with 1.4 or
  1.41 predates that. 1.01 and 1.02 don't fit that sequence; they may come
  from a separate line of NISE releases.
- **Library matches** count the library members a game uses whose code is
  identical to 0.86.2's or Release 2's. Few matches mean an older library
  (Tempest 3000's and Freefall's libmml2d is older than any we have);
  libm3dl matches mostly because version 3.05 was unchanged from 0.84 on.

"Packed" programs were put through `coffpack`, which merges everything into
one section. The signature scan in nuon-sdk-decomp's
[`docs/games.md`](https://github.com/jim-edwards/nuon-sdk-decomp/blob/main/docs/games.md)
has the full per-library counts.

## The May 2001 games

Space Invaders XL and Iron Soldier 3 are the two games we have taken
furthest, because they were built with the same SDK, and one of them
kept its full symbol table.

| | Space Invaders XL | Iron Soldier 3 |
|---|---|---|
| Repository | [nuon-space-invaders-xl](https://github.com/jim-edwards/nuon-space-invaders-xl) | [nuon-iron-soldier-3](https://github.com/jim-edwards/nuon-iron-soldier-3) |
| Program | one `nuon.run`, 139 objects | a loader and 9 programs in `programs.dat` |
| Symbols | complete, with debug information (1168 functions in 111 files) | none |
| Rebuilds byte for byte | yes | yes, all 10 programs |
| From libraries | 111 of 139 objects, 106 of them rebuilt from source | 328 objects across the ten programs, placed from their code and relocations (`nuon-libplace.py`); 1,596 of 1,626 library functions rebuild from source |
| NISE 1.54 | 44 of 46 functions match our C | 44 of 46 |
| Built | 3 to 5 May 2001 or later (`crt0`) | 18 May 2001 or later; disc labelled "5-21-01" |

Both programs' own code (Space Invaders XL's 22 C++ files, Iron Soldier
3's game code) came from a compiler we don't have; see
[Toolchains](Toolchains#the-game-developers-compiler).

## Library code rebuilt from source

`make games` (after `make exact`) scans each game for SDK library functions
with the rebuilt Release 2 libraries as one more build. Of the library
members each game uses, how many match a build in full:

| Game | Members used | Best SDK build | Rebuilt from source |
|---|---:|---:|---:|
| Ballistic | 32 | 25 | 22 |
| Freefall 3050 A.D. | 44 | 23 | 25 |
| Iron Soldier 3 (loader) | 37 | 28 | 27 |
| Crayon Shin-chan 3 (Korea) | 34 | 28 | 25 |
| Merlin Racing | 54 | 46 | 39 |
| Space Invaders XL | 90 | 78 | 68 |
| Tempest 3000 | 27 | 11 | 12 |
| The Next Tetris (Toshiba sampler) | 58 | 39 | 19 |

The rebuilt libraries are Release 2's code, so they fall short where a
game linked another version (the May 2001 build, or the older libmltxt
and libmml2d the Next Tetris sampler has); the game repositories rebuild
those versions with their own variants.

## Games not yet looked at

Any NUON game not listed above. The quickest checks are the NISE version
string and the `crt0` tags:

```sh
strings -n 6 nuon.run | grep -E 'libnise version|\$Id: (crtcore|c_patches|patch)'
```

Results for more games would fill in the gaps between SDK releases.
