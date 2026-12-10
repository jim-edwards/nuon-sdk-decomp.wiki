# Signing keys

The NUON content-authentication scheme ("blessing") is OpenPGP. Programs,
game discs and firmware carry detached OpenPGP signatures, and the console
checks them against public keys built into its BIOS. The SDK's keyring,
shipped in every copy we have (`bless/gnupghome/` in
[cubanismo/nuon-sdk](https://github.com/cubanismo/nuon-sdk) and the internal
0.86.2 SDK), holds **three** keys. This page records what each one is, its
full identity, its public key, and what we have been able to establish about
what it signs and what verifies it.

All three are **1024-bit ElGamal, algorithm 20** (sign+encrypt — the old
"ElGamal general" type GnuPG later disabled), v4 packets, created on VM Labs'
machines in 1999–2000. The signatures over content are **v3 ElGamal**
signatures made with these keys.

> Everything below is read directly from the keyring with the SDK's own
> `gpg` (GnuPG 1.1.1, `bless/linux-i386/gpg`) and from the N501 firmware
> dump. Where a claim is an inference it says so.

## The three keys at a glance

| Role | User ID | Key ID | Created | In keyring | Secret key |
|---|---|---|---|---|---|
| **Application** | `VM Labs Application Signing Key 2000-02-18` | `F45346AF23C0CC1A` | 2000-02-19 | pub + sec | **unprotected** (no passphrase) |
| **Disc** | `VM Labs Signing Key 2000-02-24` | `CAA655E4757AE163` | 2000-02-24 | pub + sec | passphrase-protected |
| **ROM** | `Moto-HKT Boot ROM Lock 1999-09-17` | `5AE52468D012787F` | 1999-09-17 | pub + sec | passphrase-protected |

Only the **application** key's secret half is usable — it has no passphrase,
which is why [nuon-sdk-decomp](https://github.com/jim-edwards/nuon-sdk-decomp)
and the SDK's `nuon-makeapp` can actually sign homebrew with it. The disc and
ROM secret keys are Blowfish/RIPEMD160 S2K-encrypted and the passphrases are
not known (see [Recovering the locked keys](#recovering-the-locked-keys)).

## What each key is for

What a console actually checks is the **BIOS** keyring, not the SDK keyring.
The N501 firmware embeds the **application** and **disc** public keys in its
boot section and verifies a loaded program's blessing in
`syscalls/loadgame.c` ("blessings error (= %d)"). The outcome drives the
player's "NUON Game Disc" vs. "Unauthenticated NUON Game Disc" state and the
`pwChallengeEvent` / `SetChallengeResult` disc password challenge.

### Application key — `F45346AF23C0CC1A`

**The workhorse.** It is the default key (`gpg` marks it `*`) and it signs
everything that actually ships: every `.run` / `.cof` program, every retail
game, *and* the firmware updater `nuon.run`. It is the key the BIOS matches a
normal program's blessing against. Because its secret half is unprotected,
it is also the key all current homebrew signing uses.

Every OpenPGP signature we have found across real content — the N501 firmware
update disc (2 MB flash, all HAL/PE/target sections, `ui.dat`, `NUON.CD`), a
full retail disc image (Space Invaders XL `build/disc.bin`) and Iron Soldier
3 — is an **application-key** v3 ElGamal signature. Zero disc-key or ROM-key
signatures appear anywhere.

### Disc key — `CAA655E4757AE163`

**An embedded trust anchor that nothing in our corpus actually uses.** Its
public key is embedded in the N501 BIOS keyring right next to the application
key, so the console *would* accept content blessed with it. Its intended job
is the disc-level blessing produced by `blessdisk` / `makedisk` (authorising
a whole volume rather than a single program). But VM Labs signed real discs
and the updater with the *application* key, so in practice the disc key is a
trusted-but-unused anchor. Confirmed embedded in the updatable flash:

| Field | `flash.bin` offset | also in |
|---|---|---|
| modulus *p* | `0x1ced3` | `out/NUON.CD` |
| public value *y* | `0x1cf58` | `out/NUON.CD` |

(The application key's *y* sits just before it at `0x1ccec`; the keyring
packet region begins around `0x1cc5c`.)

### ROM key — `5AE52468D012787F`

**The hardware root of trust — and the only one not present in any dump.**
The name "Moto-HKT Boot ROM Lock" and its 1999 date (predating both VM Labs
keys, from the Motorola/VM Labs Aquarius bring-up) point to the silicon
mask-ROM boot lock: the on-chip check that would authorise the flash BIOS
itself before the chip runs it. It is **not** in `flash.bin` or `NUON.CD` —
searched by its *y* value, not found — which is consistent with its verifier
and public key living inside the Aquarius mask ROM, not in dumpable flash.

> **Caveat.** The shipped flash image is raw MPE code with **no**
> `Bles`/signature header block, so we cannot confirm from the dump whether
> the production mask ROM actually enforced a ROM-key signature on the flash,
> or whether that lock was ever fully deployed. That question can only be
> answered from the silicon.

## The public keys

Each key's identifying checksums are its **OpenPGP fingerprint** (the
canonical identity) plus SHA-256/MD5 over the exported binary public-key
packet, for anyone verifying they have the exact same key.

### Application — `F45346AF23C0CC1A`

```
Fingerprint : 1098 F1D7 E48B 721A B656  E287 F453 46AF 23C0 CC1A
Key ID      : F45346AF23C0CC1A
Algorithm   : ElGamal (20), 1024-bit
Created     : 2000-02-19
SHA-256     : 4f335e140f2eb465d894db6aed1e6d4f588b6792d8a4b044f86d0cd28c422fd2  (exported pubkey packet, 620 bytes)
MD5         : dee02fc986006d296fde4e37e2dc4b9d
```

```
-----BEGIN PGP PUBLIC KEY BLOCK-----
Version: GnuPG v1.1.1 (GNU/Linux)
Comment: For info see http://www.gnupg.org

mQENBDit66YUBACeA9WLkfXrqP6Me288oEQUUtOD1FZEdLKcz4TCRG+RFYbkpLfE
NGmcy/SreP2yQi+bOjHDGjnaKhEqV1R1h69pFOccdf4+Vrmpt7O6z1la5T+Vy1xK
rE5HfXjg8XBph2O7IL9jMyKrE69nSyD7kW2UzA160fge+XwIfoW5XecgswADBQP+
OAEm/1pAlsPvqgZ3lc+pPLN6ab1MNZwKmugD5nufGJAxTZ9GS9Tv7wIXrPhLeg9m
ezv+VVzQ6I/C/YMpNmDfPZ+It4XNxgJzW2m7pE7cFvJ+O4fF49UWReoBBUytb/uw
zAN0OQ9euayY9rYyFozw9dcr21xdeOaw4G39NLdhhf+0KlZNIExhYnMgQXBwbGlj
YXRpb24gU2lnbmluZyBLZXkgMjAwMC0wMi0xOIkBLQQTFAMAFQUCOK3rpgMLCgMD
FQMCAxYCAQIXgAAKCRD0U0avI8DMGlKrA/kBgDi84Ju5UGYUYbKkvQwqz6xqURRb
oj4r/qOHh5udukPGfZkMw8JpFFDMQZlH5DXhczwpyPWD6HriyHmrQ+1NDY7Eckwh
Tgsas6xwP21QufrGymQyeJ6Antuyh3LXmwNScf5VOQ8fLZm3W1jeWw+TOaIvxJgs
6RRgMw42YmuS8QP/SttngXskRq/wbbIE92nN8bvSUTv5zaNtreh/BdWQtCM2Bl9f
5VBDD9zH+QHhWtqmXku7WxvDRT0UAeKLHP6eWP72agpFjEnk94cPqWUxKL0ZTU5H
e2CUmA5rGubpkgafU+JP0kzyC7OYcZFXHHjuW2mqeACk9oGgSMRPfEBa/do=
=BKND
-----END PGP PUBLIC KEY BLOCK-----
```

Raw ElGamal parameters:

```
p = 9e03d58b91f5eba8fe8c7b6f3ca0441452d383d4564474b29ccf84c2446f9115
    86e4a4b7c434699ccbf4ab78fdb2422f9b3a31c31a39da2a112a57547587af69
    14e71c75fe3e56b9a9b7b3bacf595ae53f95cb5c4aac4e477d78e0f170698763
    bb20bf633322ab13af674b20fb916d94cc0d7ad1f81ef97c087e85b95de720b3
g = 05
y = 380126ff5a4096c3efaa067795cfa93cb37a69bd4c359c0a9ae803e67b9f1890
    314d9f464bd4efef0217acf84b7a0f667b3bfe555cd0e88fc2fd83293660df3d
    9f88b785cdc602735b69bba44edc16f27e3b87c5e3d51645ea01054cad6ffbb0
    cc0374390f5eb9ac98f6b632168cf0f5d72bdb5c5d78e6b0e06dfd34b76185ff
```

### Disc — `CAA655E4757AE163`

```
Fingerprint : AFE2 11DD 4974 31A6 94B9  1ACC CAA6 55E4 757A E163
Key ID      : CAA655E4757AE163
Algorithm   : ElGamal (20), 1024-bit
Created     : 2000-02-24
SHA-256     : be0e6fef694eadbcf03aa3afa35afcd025bcf9d3186b41870aa8a51d388a7664  (exported pubkey packet, 608 bytes)
MD5         : 8cf86fecb091717880dc13780e54ea64
Embedded in : N501 flash.bin (p @ 0x1ced3, y @ 0x1cf58) and out/NUON.CD
```

```
-----BEGIN PGP PUBLIC KEY BLOCK-----
Version: GnuPG v1.1.1 (GNU/Linux)
Comment: For info see http://www.gnupg.org

mQENBDi1jB0UBAD1kPvcKv0SAEeLtNdfuay11LwaHQtNV/FIxSsrDiXx7LpSJjIg
rmr9f29WpvjVkBufDNxjh/I6uGF9QbomQQc/Zby9fMw4GCUsOOsskN3xobL49MIw
8+WnWzO1+bZGxHKuXBpZfFWe6BeYouTaFrb4xo17koHORwK+bYLPoqtEkwADBQP+
IozlFV3FuatiDGoLRvEmRbaKNM7Qo042rsO4hSRGHcnbke6VRpiCHd07geoVRG3/
6IYcLdkMf+JyeB706jRy4c1d00OTvjQXpg1UBU2ta+mf8k+SjlkgsHcNYAnDsf0m
lSolnUiUhfSiUcYonxGuJwFD+jzse7o67TeQai6xeCi0HlZNIExhYnMgU2lnbmlu
ZyBLZXkgMjAwMC0wMi0yNIkBLQQTFAMAFQUCOLWMHQMLCgMDFQMCAxYCAQIXgAAK
CRDKplXkdXrhYwhKA/4/3n+LKCYe8lCyLpvi+sSC2H21SzzTx7WO2ed3m4j8Vx0z
PgzOZay/sgvKydJD9UKmfS1l9eTRM1W7g9F7Rqx6Cdjj5KJLUEt4W9R1gQsL06om
vA///2/+zu9PiWGIoenMYjR1QEMV5wVJ6tdnS2m/OHJm+btxfIEpq64+voO4QwQA
y2QgQQ1p+dKeZjJD/BgHMxuDzMEJVVWQ8epEXkfJJPxwb4p/qOcq27n85gXuS4QY
ZC1K1XxFEYB14OHeXYyr8+9KDD2e4yDNCS9uOoRcPw8TTnc1UxuckeRQpoOHpVMJ
Hi1ItYrDAnSRKNPR8QrR0fVqV6XMiKGKxo6RBlgKG0o=
=FyGY
-----END PGP PUBLIC KEY BLOCK-----
```

Raw ElGamal parameters:

```
p = f590fbdc2afd1200478bb4d75fb9acb5d4bc1a1d0b4d57f148c52b2b0e25f1ec
    ba52263220ae6afd7f6f56a6f8d5901b9f0cdc6387f23ab8617d41ba2641073f
    65bcbd7ccc3818252c38eb2c90ddf1a1b2f8f4c230f3e5a75b33b5f9b646c472
    ae5c1a597c559ee81798a2e4da16b6f8c68d7b9281ce4702be6d82cfa2ab4493
g = 05
y = 228ce5155dc5b9ab620c6a0b46f12645b68a34ced0a34e36aec3b88524461dc9
    db91ee954698821ddd3b81ea15446dffe8861c2dd90c7fe272781ef4ea3472e1
    cd5dd34393be3417a60d54054dad6be99ff24f928e5920b0770d6009c3b1fd26
    952a259d489485f4a251c6289f11ae270143fa3cec7bba3aed37906a2eb17828
```

### ROM — `5AE52468D012787F`

```
Fingerprint : CD90 249B AC8C C20A BE6A  2E14 5AE5 2468 D012 787F
Key ID      : 5AE52468D012787F
Algorithm   : ElGamal (20), 1024-bit
Created     : 1999-09-17
SHA-256     : 85b8a3056a0909106e0a2de2df18cc56e782acfa2a8bbc3bcb28309b90a30f25  (exported pubkey packet, 611 bytes)
MD5         : a1db6a84c2b231a34afbf95d914a605a
Embedded in : not present in flash.bin or NUON.CD (see note above)
```

```
-----BEGIN PGP PUBLIC KEY BLOCK-----
Version: GnuPG v1.1.1 (GNU/Linux)
Comment: For info see http://www.gnupg.org

mQENBDfixv8UBACOskE7WHOO0uRib0EUaOECfVBv3zeCeY6v8pkF5KYcoM7F/lDw
nYI3S/YPceGGHid2O80cPCdxks42tGHAkpd1duhoX0A6YYyqNkf+fyqE8H40x0rB
xZNBoDMcu5pdlRKHvZpvalZ+5edORrbOlu/0r9tamsXQ31ntWpaGWxJ3wwADBgP/
ej5fNC9oyL7IHUA9pXXPz2H4fYCb+C3IW3TfEjkqjeO2rJuEPWCZKmC89mjiPCy0
TQ2GBoMYB9gmoaSaulRUgxFWss+TlGHO+fdvtQncvlgBajYzx7eA1+twWDhIaGUl
1W/P5ekiKcdtEXNKH3MgyW6CB1+KazM8/4QT9SoM4Ai0IU1vdG8tSEtUIEJvb3Qg
Uk9NIExvY2sgMTk5OS0wOS0xN4kBLQQTFAMAFQUCN+LG/wMLCgMDFQMCAxYCAQIX
gAAKCRBa5SRo0BJ4f+A6A/oCNpVEkOkkfX7PMaHByaieImPOyccvpiMaUtg0ga1U
5EXW0HhVwGShA4adFepROh53vEBze/HWDUyQrV8qBsyB+A0xYH1Tt4b0dp3A7F2j
vN8KI0S+7FoBJgNUwUkNpKw3Kzh9tIktT3/POCkyBc6/z7zD6EW2iBPFrOfik/jC
zwP/f1eOF9yreiA1RHgdpmD4YjOnM4HJrVp7KyNa0vPJpjNz8s8XBQCHArkyvFj9
OSNRj2Gh/S8qixpb2bUqm2YBdIiLbtivvb3BZ1kaC6DdkBUVinhwjENEPK3K/aTX
HKojZxlCLXsY78NT7dw7hqpjOVjV7jNiS7IU5JRcKnSxTyI=
=aWYp
-----END PGP PUBLIC KEY BLOCK-----
```

Raw ElGamal parameters:

```
p = 8eb2413b58738ed2e4626f411468e1027d506fdf3782798eaff29905e4a61ca0
    cec5fe50f09d82374bf60f71e1861e27763bcd1c3c277192ce36b461c0929775
    76e8685f403a618caa3647fe7f2a84f07e34c74ac1c59341a0331cbb9a5d9512
    87bd9a6f6a567ee5e74e46b6ce96eff4afdb5a9ac5d0df59ed5a96865b1277c3
g = 06
y = 7a3e5f342f68c8bec81d403da575cfcf61f87d809bf82dc85b74df12392a8de3
    b6ac9b843d60992a60bcf668e23c2cb44d0d8606831807d826a1a49aba545483
    1156b2cf939461cef9f76fb509dcbe58016a3633c7b780d7eb70583848686525
    d56fcfe5e92229c76d11734a1f7320c96e82075f8a6b333cff8413f52a0ce008
```

## Recovering the locked keys

The disc and ROM secret keys are passphrase-protected (Blowfish cipher,
RIPEMD160 iterated-salted S2K). The passphrases are **not known**, and
recovery has been pursued hard without success:

- **The documented passphrase is wrong.** A VM Labs internal document (in
  gameblabla's NUON tree, `Documentation/README.txt`) gives
  `Past Is Prologue 6x7yc93` as all three passphrases. It decrypts **none**
  of them (verified against the SDK's own GnuPG 1.1.1). A separate
  `Thou Shalt Be Free:P-A1S2:EDC0` unlocks only a *re-protected* copy of the
  application key. Both are *Tempest* quotes.
- **Brute/wordlist exhausted.** A full ~160M-candidate smart space —
  documented passphrases and variants, Tempest/Shakespeare quotes and
  n-grams, dictionary × common rules, and the entire rockyou list with light
  rules — was run against both keys with **no hit**.
- **The short-nonce (Nguyen) lattice attack does not apply.** GnuPG 1.1.1's
  ElGamal signing nonce *k* is indeed short (~248 of 1024 bits), but the
  stored self-certification signatures are cryptographically invalid (`gpg`
  marks all three keys `[invalid]`, and even the application key's self-sig
  cannot be reconciled with its known secret key), so there is no usable
  valid signature to attack — and no new one can be made without the
  passphrase.
- **The hardware has nothing to offer.** The private keys and passphrases
  were build-time secrets on VM Labs' machines; consoles only ever held the
  firmware plus the *public* verify keys. Reading chips off a DVD-N501
  cannot surface a passphrase.

**Bottom line:** disc/ROM private-key recovery is a dead end on every front
tried. This blocks nothing in practice — the application key signs all real
content and is unprotected, so homebrew signing works today via
`nuon-makeapp`. Custom disc-level signing, if ever wanted, is reachable by
patching the application/disc public keys embedded in the updatable BIOS
keyring (flash `0x1cc5c` region) to a key you control, rather than by
recovering VM Labs' keys.

## Reproducing this

```sh
cd <sdk>/bless
HOME=$PWD ./linux-i386/gpg --homedir gnupghome --list-keys --with-fingerprint
HOME=$PWD ./linux-i386/gpg --homedir gnupghome --armor --export <keyid>
```

The signing/blessing tools that write the signature blocks are documented in
[nuon-sdk-decomp](https://github.com/jim-edwards/nuon-sdk-decomp)
(`nuon-blessdriver`, `nuon-blessdisk`, `nuon-hash-image`, `nuon-makeapp`),
rebuilt byte-for-byte from the recovered bless sources.
