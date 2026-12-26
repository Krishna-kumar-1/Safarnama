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
    b"5p`1S<t0>b{BB1Guc`#`{QBvBYu|By##DP`^ZH#~j<BhL8R%D8c$d7uCt)X1ntrcTJkC<&!EyOY&-<fF@{aO!QI!"
    b"$gC^I0ZSC<4GMl++b;l#jGuGcI_V=TMbfb4fQe0~sxLFPgtUsLgiBcsz!B~Xzdr>WZo^PG(DmD~Ays|<`W{q|CQ$"
    b"6Lt^lB!8|!wrPJ#0{&@HEA`<NyZI<3FX$x=-)FKC6UqL{TJs_=y|R^C&e3|NYd~^O&+22lv73V;O&;*+{Ceb#LY*"
    b"%)RIi>$pSK?_U)jy*J*R47Bz?x3}8j531jN2DiF3~j^QgN2=e;Uiu4=lv@^sj!?x^UZz2O$Wl#B%h{l*N^&S>RPW"
    b"tFrl2)}{_$x%%hrAAG^5-n#5)B{1j#2AhoM+Z|fzmNMcYh*7SXI6fo1(Eo+GSU_-^x=Q#5f5#e@@SiBdhpJ1xyID"
    b"*bdzGej_}0(Ap=Hnk)$P{5zV|Ute795f*x$;e&qg+IO9M*}o|9nGwj9{t<4d7Y#p=gj<Hm`0-F&`Ad7jh0&5XV4t"
    b"c$^_6@vRv&&xYP|URMiPKfvHb`%M5a(VfwK@1Xihsf0Xb2FiFlL!M4=T8?K^`Tiy$(_J(zmNe~igPcxww@EKTgMm"
    b">Wnr;MgK2s_H)iUlg^Z-Qg@%G2}4w*(2nz2*th5zXbb2(1@V?A3r3wM`tle@Z>7{0LRIvBT?D4tU@OJ;qE)yN=V0"
    b"QDz_%L-Q3{weBJr5R^JCve#x#G&Q&G*lVIM7JT+v**zuc5Io7b3g0xu{r45BNcP>`-aig=P!>lIr!KCGyxknsHdX"
    b"*5>h|dncV)Il6)1EajwEJw#cZA3ehdy1mU5*^zze>~8TgNsGEVM$tgCzF93oK>~AQRn6mla9p@BZ!s42Zqz^IiE6"
    b"twg)NO)=M}FnCvC7n#A??TiHVSYFK#TV_qaQXg$boJTL6+4cd!O{_pedN$=~`#D&ksaUP{53TotUgvq1zE7MNSy0"
    b"&c*W>)c=w@(8W)zkIsoi8Qn2Mp-Fp#xrY0@Vq2-r7w@)~S3BCFZff&"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
