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
    b"ck?*%4#l1XkcW@DkL0{%GJ1DTwu$>P->ut9TOoh~t?)h)R4M3Cg<gk9Cr!t85$MZh`p6Nm(x+SOuTnqVw;u!^rfV"
    b"vUJ`9NPLt6~5Ia#p)%?hmm`(-86vQn!128>0*<wFrRagTF?R6RAb1KDL#-|BLg1mk$$pbl>Z%lec<Z&h3_oS;z_v"
    b"9vgQ?6`&<)3*eUYMe-X*YaOwNSWe@17em%+1{nF*2@V@K)QaDzlQm!Fu7rr`=>!4U>6{{OXEvcN)<)scVi+BntMR"
    b"eN#legmYwGRdoO%a56yOxVg&)wA7sPMQtp)f@{l_8qcq7S@nI^&O5m1pv#MiUaV~r3!bo3VPved?3TN9iT00}erX"
    b"MTBUyIT&>9b^^jcT+^%g(vlUXr}W<{m2UM*trSsez3S44Q{-vAdg_=9^cxl%8RDjT!@=!;5-Qg${Z1ljUbSHVL{d"
    b"V3GaG+hC|kAb$GARl=P?Hty*(XF4P3qwJc>AkY4`Mpo4hoY|@8EYQD<w2<&hj!FvOk-#=&Cr_%cDH2y#kvLwA)g4"
    b"CK;~O!4il+$zA@Ct_FEeUO^7o2$rY-jae4>PwcknF!1@=RNENeO9bcA)u+2<aW-*%c5)}=1w*(iyPV~ax6OVK=}s"
    b"Kjp20Lw6Q$riV)M{uOK$Ou_~N7sA$-#a|FCK3R+J^6HLH+<E#w%LT%%QV-=M&qnkAWo=HKww24W?#T=ZvGU@=65|"
    b"q!(34ukUcUx6;=ZCkZ_au1LIhVh6(L69C{;n*Q$uHI!<>o;y;Exeb0F{R7ZPhbFxXC=64(~cERwei}}NF=8dPDN3"
    b"UH_DY>_q?rAB>U8)1JTpzqWtiyVsP2{K6y6i@_^1aODLLn2$^cTexP<oUBztJ<x<AO<R!qiz%?cDVmMyNy(4Z~%$"
    b"tm8Xn(^b`V9;L@lgK`e?9lDt)Chy-@f-0>~=V-wM^h7QtFNCuTxA0{ef%Yr)Av*l;KGlggYJs2aZ=wa1xd^}vobg"
    b"^c#>AYItRQr;FBmGB;)eX3&+R(8cWyo25<327!?-y{e&U){uaPrr=Ye-{kQnoTpzG|9&j16g34oxa5a<Y3CXtz;u"
    b"3I6ou&QqfHYj@b(a1V%7-hu8+PE5XGF-1iLlT+Z8yb<_yZO_SK@kzzteTfQ(B{WZs+KQ_S8I@m?9{gCDoOhS3QR`"
    b"<ij!e)H^czLAd(S|h`pf^j4aysiK7gUvSV24_k<cQSF>&zet>b9pY;vo9(mdJOhH-JbxSmoH%2K}7QB$<HkV)+6d"
    b"W2lSO^-?Wrb)`bD(uDpgw*I3EY}~mZujDP5X=_Ci{iohaeb|j?Y*t!b2-gH)CJa;mv=$Ro|S?p#%wLiQJcjkJ9}*"
    b"=FLxRZ+5M^=y?V*c6i5%<Ji^)X)TVNBwpO3E)8|6aYZl!;*(=fm9Mkw+?*?4{$C(p4|QTbF5IP8gp!LAg);i-rsy"
    b">AAeclY?1VBuk-l(^Tcwc&HF+3~DRTQ*zfzNiB*)s8P2+cEVwpAo4|aX3k@m{;WxOUbbMQ^S%Gr3J?K|VgZ>6~fY"
    b"HVlpl?Qt?<UHCW_1?(jmof1@V&rf)dZe0mMH%Ljdjcu%Oe_OTRCID}#m7`=z?@k`U*?)&(xuL(gLa5W>69hY?-{<"
    b"VNa>Q|HAVxvTLbu`$=2K&VL|4uAzUp(6L2O7R!n14S*zuUq}}SnLZ{O%h_7-COb4%~nn7y>x_|5vdN%4>({1b%#0"
    b"TmPfCGOi#;HN!jlW3wr=4jewt<OQ2@kWnk5gt4HWywec!ksbq0$tpsW}NLzBoGP$8$A(SE$|=FZ1NRPA!{9r|VWr"
    b"{3mcKC)Iy=;9xF*g;#sb0W06`rzK&`UMF1?`Q5RrK#1kqlv!v9xSd}A`a@rCx}?NTjZG;G)sc>P$rmFpxcz3nmYI"
    b"0LF`=-#nNHu}K!`lqHjY={hna&SLOCyATM7gpaMA!JdgFcI1*Apd0lycu3#=8=+em<gD{@E`s3~=8OY*xjDstDAh"
    b"eMI(+~Z|eMw<DS?`y9i;UycZRyb|"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
