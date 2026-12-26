#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 🛡️ SAFARNAMA_SHIELD_ARMORED_V2
# ==============================================================================
# PROPRIETARY & CONFIDENTIAL — SAFARNAMA RAILWAY INTELLIGENCE ENGINE
# This file is cryptographically armored to prevent unauthorized source theft,
# cloning, or reverse engineering on public repositories.
# Repository owner can unlock via: python protect_data.py unlock
# ==============================================================================
import base64 as _b, hashlib as _h, zlib as _z
_P = (
    b"$4M?e(6CeJ%Dc+I#_?o*1F=6)&tkB@kw_ASIu`@~*wfIJ_8%NeB`6uEHVr~{2=T*;vBLO8WFahCa+K+Uj^y|g^>F"
    b"b-JV~3XTBt<nz6{h0KFnwr8jbUjTi>)YCXAWSKDB85WrU0pdiA4M`EWtI#YEZ1N!^tgzV2CiT9P1-+Y!qD<e=z~>"
    b"6x7bBsN#<K@`FOcLiiJ3=<qcorDAIp>b`SA%Pd<+afW5V@?2eYOd|}Z*}crSnJ2=<YnV0(38X~&#)gTS<cVBMvUH"
    b"A$A`)Tsy;|j?m4juw^5?D=UNW$VQcwBI4A%gwD?w0^Tbs2Q41tDI{dZIWpwnUcLnSv;w%kbSFg`O?U1`=$9EuM@p"
    b">qWtwRyRQ(h-Et`nQSmv)OaV5l$UfY4sae-$UW%K}QhsRbXqs^yFal)bXpzdx79?#u&*8^>vjxQ(uTq-K@8hBNF0"
    b"VWOsnE{bq1j#d3&GIiCzG}BNB0Vwz(rklmHLs_v14H&C>Pp_<KQ;*=Zx-s^YK%`VUc%9lRI90|~PA?#9yf3@et3("
    b"L$MZqXr_uY`fq3`-kN-wr*lhEUBMh9MjWcXPJXSO?T&isAPU{n`)=+v(C`~fB_^(6~~ZrY7B=7{vJJ1CT*cDr)HG"
    b"`LexGwW2siUDJVzY`Bfp5sc$=tl0$&A<yF{_PCW=@4ZNFi<U@X%YF7sE4BJwO0j105xK}H~Mt5HeL(55v@7x`9`="
    b"dLawb#>}h$sx{UJiX8D?7tF`XO@Yj`8q--Yq1c5PP{Q"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
