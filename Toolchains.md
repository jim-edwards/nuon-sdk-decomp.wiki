# Toolchains

Every NUON SDK shipped VM Labs' own port of GNU C (`mgcc`, `mg++`), their
assembler `llama`, and their linker `vmld` (driven by `collect2` from 0.85
beta on). Matching a library or game byte for byte needs the exact
compiler that built it, so this page tracks every build we know of and how
to tell their output apart.

## Compiler lineage

GCC was VM Labs' only compiler. According to one of their developers,
the port started from GCC 2.6.3 or a 2.7 release, followed the egcs fork,
and stayed on that line when egcs became mainline GCC with 2.95. (VM Labs
looked at LCC early on but never built anything with it.) So every `mgcc`
below is the same port, moved up to a newer GCC from time to time. When
Release 2's `compiler.html` says the compiler "is now based on gcc 2.95.3
rather than on egcs", it is describing one of those upgrades. The versions
still generate recognisably different code, which is what this page uses
to tell them apart.

```mermaid
flowchart TD
    g27["<b>mgcc on gcc 2.6.3 or 2.7</b><br/>the first port<br/><i>no copy</i>"]
    egcs["<b>mgcc on egcs</b><br/>egcs 1.1.1, cc1 of 9 Feb 2000<br/>SDK of February 2000;<br/>the line ran to 0.84 (Dec 2000)"]
    g952["<b>gcc 2.95.2 mgcc</b><br/>SDK 0.85 beta and 0.85<br/>(Feb to Mar 2001)<br/><i>no copy</i>"]
    may["<b>May 2001 build</b><br/>built the C library and NISE<br/>in Space Invaders XL and Iron Soldier 3<br/><i>no copy: emulated</i>"]
    lin["<b>gcc 2.95.3, Linux</b><br/>cc1 of 28 Mar 2001<br/>SDK 0.86.2"]
    win1["<b>gcc 2.95.3, Windows</b><br/>cc1 of 29 Mar 2001<br/>SDK 0.86.2"]
    win2["<b>gcc 2.95.3, Windows</b><br/>cc1 of 13 Aug 2001<br/>Release 2"]
    dev["<b>Game developers' compiler</b><br/>Space Invaders XL's and Iron Soldier 3's own code<br/><i>the egcs mgcc, or a build close to it</i>"]
    g27 --> egcs
    egcs --> g952
    g952 -. probably .-> may
    g952 --> lin
    g952 --> win1
    win1 --> win2
    egcs -->|"built (or a close build)"| dev

    classDef have fill:#dafbe1,stroke:#1a7f37,color:#1f2328
    classDef missing fill:#fff8c5,stroke:#bf8700,color:#1f2328
    class egcs,lin,win1,win2 have
    class g27,g952,may,dev missing
```

Green: we have it. Yellow: known only from documents or from code it
generated.

## The builds we have

| Build | `cc1` built | Base | Host | Ships in | llama | vmld |
|---|---|---|---|---|---|---|
| February 2000 Windows | 9 Feb 2000, 19:18 | egcs-2.91.60 (egcs 1.1.1) | Windows | the SDK of February 2000 (`bin`; its `bin-linux` has llama and vmld but no compiler) | 2.51 (18 Feb 2000) | 2.8.1 |
| 0.86.2 Linux | 28 Mar 2001, 16:03 | gcc 2.95.3 | Linux (compiled with egcs 1.1.2) | 0.86.2; cubanismo/nuon-sdk `bin/linux` | 2.80 (5 Jun 2001) | 2.9.14 |
| 0.86.2 Windows | 29 Mar 2001, 00:05 | gcc 2.95.3 | Windows (MinGW) | 0.86.2 `bin/windows` | 2.80 | 2.9.14 |
| Release 1 and 2 Windows | 13 Aug 2001, 20:29 | gcc 2.95.3 | Windows (MinGW) | Release 1 (with llama 2.83); Release 2; cubanismo/nuon-sdk `bin/win32` | 2.83 (31 Aug 2001) in Release 1, 2.84 (20 Sep 2001) in Release 2 | 2.9.15 |

The date is the `; compiler version` line every compiler writes at the top
of its assembly output. The two March builds have the same 126 named
instruction patterns; the August build's machine description has 123 (the
`movti` patterns are gone), and code it generates differs in places.

nuon-sdk-decomp calls the 0.86.2 Linux build "linux", Release 2's "win32"
and February 2000's "feb2000", and runs the Windows builds under Wine.

## Telling compilers apart

What each compiler's code looks like. These are the traits we use to
decide which compiler built a library or a game.

| Trait | egcs `mgcc` (Feb 2000) | May 2001 build | 0.86.2 (Mar 2001) | Release 2 (Aug 2001) | Game developers' |
|---|:-:|:-:|:-:|:-:|:-:|
| Shift folded into a logical op (`or r1,>>#-16,r10`) | no ¹ | **no** | yes | yes | ? |
| Shift folded into an add (`add r13,>>#-2,r10`) | no ¹ | yes | yes | yes | no |
| Calls through a register (`mv_s #_f,r8` / `jsr (r8)`) | yes ² | no | no | no | **yes** |
| `nop` between `ld_v (r31),v7` and `rts` in leaf functions | yes (then `rz` restored) | **yes** | no | no | yes (then `rz` restored) |
| Signed 16-bit load | `ld_w` + `asr #16` | `ld_s (rA),rA` + `and #$ffff0000` | `ld_w` | `ld_w` | ? |
| Saves `rz` in functions that call nothing | **yes** | no | no | no | **yes** |
| Frame pointer move packed with the register save | **no** | yes | yes | yes | **no** |
| C++ exceptions (as libgcc was built) | ? | setjmp | setjmp | DWARF 2 | ? |
| `BIGGEST_ALIGNMENT` (stack arrays, switch tables, doubles) | ? | **32 bits** | 128 | 128 | ? |
| Library call for comparing doubles | `__ltdf2`, `__eqdf2`… | **`__nedf2` for all** | `__ltdf2`, `__eqdf2`… | `__ltdf2`, `__eqdf2`… | ? ³ |

¹ From Release 2's `doc/html/compiler.html`, on moving to gcc 2.95.3:
"Shifts and logical operations (and adds) are now combined by the compiler
into one instruction (where possible). Also, the new mgcc doesn't always
put function addresses into registers".
² Seen in libm3dl 3.05's C members, compiled in 2000, four of which the
February 2000 compiler rebuilds byte for byte.
³ Space Invaders XL's `__nedf2` calls are all in its C library, built by
the May 2001 compiler; its own code compares no doubles.

Beyond these, the May 2001 build allocates registers differently, fills
branch delay slots from the fall-through path where ours fills them from
the target, and emits C++ destructors differently. (Its tighter stack
frames, `vfprintf`'s 32 bytes smaller, turned out to be the 32-bit
`BIGGEST_ALIGNMENT`.)

### The May 2001 compiler

We have no copy, but we can come close. nuon-sdk-decomp emulates it with
two tools:

```mermaid
flowchart LR
    c["C source"] --> cc1["cc1 of 28 Mar 2001<br/>patched by <b>nuon-ccpatch.py</b><br/>(no *iorshft_li pattern,<br/>32-bit alignment, __nedf2)"]
    cc1 --> s["assembly"] --> fix["<b>fixup-may2001.py</b><br/>nop before rts,<br/>ld_w → ld_s + and"]
    fix --> llama["llama 2.80<br/>patched to shorten<br/>as 2.74 did"] --> o["object, compared<br/>with the game's"]
```

- `tools/nuon-ccpatch.py` makes a copy of the SDK whose `cc1` and
  `cc1plus` never match chosen instruction patterns. `cc1` keeps the names
  of its patterns (`-dp` prints them); the tool finds `recog`'s return of
  each one and sends it to `recog`'s failure path instead. Without
  `*iorshft_li` the compiler shifts and then ors, and schedules the code
  around them the way the May 2001 compiler did. It also gives the Linux
  compilers a `BIGGEST_ALIGNMENT` of 32 bits instead of 128 (82 instructions
  where the 128 was compiled in, or constants derived from it, with
  `MAX_FIXED_MODE_SIZE` back to gcc's 64), and names every double
  comparison `__nedf2`.
- `tools/fixup-may2001.py` edits the compiler's assembly: a `nop` before
  `rts` in leaf functions, and signed halfword loads as a word load into
  the address register masked into the destination, copying the address
  first if it's needed afterwards.

With both, the games' `findfp`, `fflush`, `fwalk`, `vfiprintf`, `time`,
`makebuf`, libgcc's C++ `new` and `delete` operators and 44 of NISE 1.54's
46 functions come out byte for byte. What's left
(register allocation in `dtoa` and `mprec`, delay slots in `tinfo`) needs
the real compiler. `vfprintf` also needed its llama (2.74): llama's
optimizer turns an `add` it moves past a compare into an `addm`, which
leaves the flags alone, and a later pass puts back shorter forms; since
2.75 that pass only does so when the two have the same side effects, so
2.80 keeps the `addm` where 2.74 wrote `add`. `nuon-ccpatch.py -f
llama274` removes that one test (a `jne`) from llama 2.80, and `vfprintf`
comes out byte for byte.

Why "probably gcc 2.95.2": that compiler arrived in 0.85 beta and was
replaced by 2.95.3 in 0.86; the games' `crt0` is from a CVS branch off the
0.85 line; and their C++ runtime has gcc 2.95.2's `exception.cc`, which
passes a destructor the adjusted object pointer where 2.95.3's passes the
original.

### The game developers' compiler

Space Invaders XL's own C++ (22 files, built on Windows) and Iron Soldier
3's game code do three things none of the 2001 compilers does:
- save `rz` even in functions that call nothing;
- write the frame-pointer move as a separate instruction;
- don't fold shifts into adds.

The egcs-based compiler of the February 2000 SDK does all three, and
calls functions through registers as Space Invaders XL's code does.
Space Invaders XL's empty functions have exactly its prologue and
epilogue, and its code comes out of it byte for byte: 7 of the game's 22
C++ files so far (`MSMemP`, `MSNPicLs`, `global`, `Lscr`, `Repeat`, `Bit`,
`File`) compile, with this `cc1plus` and its llama 2.51, into objects
identical to the game's, strings, virtual function tables and data
included, and the game links them (its repository's `src/cpp`).
`MSNPicList::Texture`, `return &m_pTextures[Idx];`, which every 2001
compiler builds 4 bytes short, was the first.

The game was compiled at `-O3`. The debugging information keeps each
function's source line numbers, and in every object the functions are in
the reverse of their order in the source, except the large ones, which
come first: g++ with `-finline-functions` saves each function small
enough to inline (by the count of its first RTL instructions) and writes
them out at the end, last first. Small functions defined earlier in a
file are inlined into later ones (`MSNFont::WriteCenter` has
`MSNFont::Write` and `MSNSurface::Draw` in it).

Space Invaders XL's own build of libmutil's `vidset.c` matches the August
2001 Windows compiler (with the May 2001 fixups), so its C and its C++ may
still have come from different builds.

## llama, the assembler

| Version | Built | SDK | Notes |
|---|---|---|---|
| 2.03 | 1998 | Merlin SDK (2 Nov 1998) | `.binclude` paths fixed |
| 2.51 | 18 Feb 2000 | February 2000 | what the February 2000 compiler's code was assembled with |
| 2.59 | 2000 | 0.82 | |
| 2.6.4 | 2000 | 0.832 | |
| 2.6.8 | 2000 | 0.84 | first to pick the short `#n,<>#m,rk` forms of logical ops, and `#n,>>#-m` for add and sub |
| 2.69 to 2.73 | 2001 | | `sub #N` for `add #-N`; `mvr`/`st_io` interchange |
| 2.74 | 2001 | 0.85 beta | aligned common symbols; still shortens `addm` to `add` where that changes the flags (the May 2001 build's) |
| ? | 2001 | May 2001 build | encodes `dec rc0` together with `addr #0,rx` |
| 2.80 | 5 Jun 2001 | 0.86.2 | no more spurious "no effect" warnings |
| 2.83 | 31 Aug 2001 | Release 1 (and its libraries) | |
| 2.84 | 20 Sep 2001 | Release 2 (and its libraries) | `breakpoint` and `halt` don't warn |

libm3dl 3.05's assembly was built with a llama older than 2.6.8: our llama
shrinks operands it left long. nuon-sdk-decomp's `nuon-asmsrc.py --verify`
writes such instructions as raw words.

## vmld and collect2, the linker

| Version | SDK | Notes |
|---|---|---|
| 2.8.1 | February 2000 | "OZ linker" (built April 1999) |
| 2.9.10 | 0.85 beta | `libfoo.a` on the command line works like `-lfoo`; aligned common symbols for llama 2.74; `collect2` added |
| 2.9.14 | 0.86.2 | |
| 2.9.15 | Release 1, Release 2 | |

## Our own toolchain

[nuon-llvm](https://github.com/jim-edwards/nuon-llvm) is an open
LLVM-based toolchain (clang, an assembler, a linker, and replacements for
the SDK's tools). nuon-sdk-decomp uses its `llvm-mc` and `llvm-objdump`
to assemble and disassemble, and its `nuon-ld` to relink the games, but
rebuilds libraries with VM Labs' own compilers, since only they reproduce
the original bytes.
