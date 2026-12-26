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
    b"F4gs}HD9l7k;NK=(fwiwQOrX^N7l4hzGxO{EHIYGJ-Vf=K2-!-jZ`^+q_iyXWR3dZ^h{^ApIFt}p^X>YKr*|#iND"
    b"-OO}_CalM4`GmZvZ$2e}1wS#O5VQqx9n;WcCVp!xIf;+z5Iw7(E$r=;ij2ww<uuPtq>EJFgbpvpI;R<zQtvhd%g2"
    b"DwAZ*KHZ)k3w7%LqXs`miQq>oFv<_MH!69>~AY)qS}HhJ4+_ebdOwV1t6tZb&)>aTpT__6T9Y=<j~!mh>uKEsEUd"
    b"q_a-_>JPViJCoa&Y<;OmpokbYyPCi5fA=|sp=N$hTnufB=6y6Qt<89V>@9I~z^(H43N;f*fB+9Z^xA*TRDN-cMe`"
    b"S3lY6GW`Jt=&Q+x`TC++Tu^1Oo{55WDuL+pe7p6^MXo)Ed+cKtNokoV`vL+RC=qLwHYAL<nsD+55&gM#uoTzW4OQ"
    b"hz3=6_^})iLY2%)Ta%Re0n|r;c>C)ZfA}Y><L>+3Dadea-kQ8R`<URu7Z08^Tc7rI?ixY(CywX**CQUAt%tP^QRu"
    b"O4bKqG7OOBVL3J}$V=<8JS{odVmiBI~vm`*X996JJfpya)<of}F_<q_+*QP~r3oZCw|0Vj0RO#BHR`Vz<~#QU&G)"
    b"eTyyYabn!=PA*1<+_UVoZV_<8@}+lPhJJCpq~e@oQu%c?A?2W&X%{RWZArBglZzS^~jj~r`g(U?FzUm%FtKo@D@}"
    b"OAJ;OjN>GKd?6jFKQd^G0K-gHb;Q_#opOWCIn8SO{vHhfZ9Al107DPEX$}F<r;I;B-dAS1~!0-F*mVIx8pVM^G13"
    b"mOvOy4htK{o2)z_zIV)f_i3#0!*l9W;4U7BfOuwgSIKhaW=hBeJOa{PXZYMn13i*iiTkye+{0(@@LYrD$0JJXr8Q"
    b"o>#nEaP=F{Aw(VWD5Nk<D9M&z*}PW=hQdbd<v1vvJ0vvWj+#owhlerG#<!ZsxBpO1l|g<C7~=2uFZL^FZp8&l>>5"
    b"Wv=zeBf<wk;+GRl$dIgv#uTK9FJ=szeDxuwo!VsM6S)zlrNJt^oDn%`SM9%w^yxN%O~`ZGVQxJMKg2ABxbY(2A@e"
    b"n7TBKn#YdKm@<6G4F}lmCtZLST0IeIyIF5N80)cx?a7owLi2+L8Pel+|vclUS@o%bYP)ZD|-~ae(?>!RA5ppVIO4"
    b"cJP)1sQl8_6={v8~W@KGX^-;J6^m)0!O=v}sYl6oRCZaiNcYVDTBti|uDGS_InGBsTv>i`Kt+8jhNUk8_jQ)2Fd;"
    b">9m1Vu2zm9px{;8dKNoKC;~gksz;7GZMGjh>BYAC?B?pE_>7G0js2cEwYqVMxd|C2ltVdy~`MS#sp_MfCQuxj9v6"
    b"nzyh5WrSKDoulR8T*In|Ehuy4gY5eG1EUi25X@VqdlfIZ)=(pZ&-0n!YLMbsyGioDfanTmxpd~;F+Za(k$KLg>1M"
    b"d2B<GC^qBC(Sc3yzMLZXYl&Pi)OeibkN<ecs9QVU4dBmWV&Lnf6>kGi141<Dfc*onXu^p4GfJ3at=l4*4w0X7%&&"
    b"Fm#a6MHh5W80?`k)VD%{KmWs!B?!myz6vQ$d7=dbT5+YeTA>_@I6wq@DKUqxBsy6z?zKf6efRh0*%tt`CA<!7f%W"
    b"A-uUoBkG2omKS-W_hCZKP7xk+0@PcgEtiSDIn&ZY`U+JTH3=^{#f79seX96NW#dtRnJr52P5+BAs1h}9Ev(~x3-("
    b"z#v!pMV+h^kR_rQhbuJLbcaj>1wvrzeMIN5U3Dy}PA8tyAx>Zd5sx9~=-PGxGKL$qrSV#2=^Ndzh!ok%M5R@h55`"
    b"A*Os-2l6zndLHP&02w$>w0bo0#P-=?P$gH1)38f^eQl@DqmDP<%4nnyOl2~W3(nDyVOg<Ngtj7++!qrO`!0@Xnf0"
    b"#~?cj$_f<vfm4ZB!{)O(E{#I&P@ecdz;@ZYSJ&9m!awGnFev~ywNC6GqOKgw&Pw=;TBdi59Maz(Px5x~56AbOe<q"
    b"xQ`5P{|Uxxh9EWn{+P{IjXID"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
