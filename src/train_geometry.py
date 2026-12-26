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
    b"uB>>2-eX_M%9pqG)8WbXZeYPl!s2|$luIan%Rgp6X>U4j67oFJ0+j%yu97&nC5UV(@Y5D|BRUH?Cn5w9EUqkN(I{"
    b"|>tslw8X1A`eqpW|Ug`%8pdc8!|liA<shk!s*uZhOUORX2oN*t0z?+rBm7C_nnc;r|AcORm=i9-C%(?A)Hb@S14^"
    b"WohCU*nV609D0V8eOs+&Kwd_N{x<|_L6cz&<5jJGsfA57t0P0`->X!^K!m``FE`^c~(9F({|)JfmREGs&!!mH%st"
    b"}N+Uy@{o-c>&=4}VQ|t(?-A(JHkcHdNbpHFX4msWbK$i+*Zts21n-Vv;UUbKT<Dk>nBqPrx{YGIhL0S6)Go*#?zM"
    b"t=mfE?P|R^4h0%Cs28;RlHmrk-tE?w2H0QtJsqP*?)ru7pA4d}>wppg1Q3(%`#;lD!;#&gr34+-93gYvHT6hvV0U"
    b"`8x>z(aIu#dy5dT4Ph3j+Jvo`S9yBgg@|fQa`;cK_?$?m*J8H!xAo0BJPcS|vSr}%P{mwsruK?~WkxUe@9J>A`bZ"
    b"!n|2^ou%m6-qcNPkxD~J9PdzTxQfHwETJzuD~g*teW(?hT-HF2BMpo!YhLW(C(+$$AN5{euB54^EFmZV``a)GHao"
    b"3A#|eDI9Um8l7uolk3(hNP8IO#5HDoy9Mcy2pT`N?22)WDX-t%__Uwz2fW>R!|Iwu_nYKBGJDpQKT!ldFjs|e~V("
    b"FqD>dSVm_SF{Q86d=#Kq!f_9l0`#)l>59pcz(k5*Y1%t~_I%-maz#H;u9>5;8VVtW#Km3oR`W;D?q{%Yq>^y+C?#"
    b";8(u<Pt%)I|XycP!QGseH=&Cb2NMb_CT>2cGHb8@@h)Rf)E^NYBE$!15?8b23p%t&B<YwDb-+Mu^Y<CjRmk_Y!Iu"
    b"iikMm3KGZ8$cY)f!}SMif-tB=Uw@|p_`vJ`?qcl@_9-Q{$ZB&3#!LnwumUSS#0y@v?#yH*-ph#k!q??wfYB5YM}Y"
    b"uFQ})R^*)`6f**sm~SfBWi-`JNn_Y;2-W}(3}*3p@tTBZ-=^ZA76we$W$Fw*^dL>T1D93NdPt-EyNz0v#QP|#X&)"
    b"Wp691atxaE)5pyzYUNTB?AhNPFl04&V;L3fV@<pRa+S5G)O&5j_%<fMgcKQ@1|M7>#>Hs#Z+<tGWQ#$JI146m~p!"
    b"{?qDK%_H(1iZQXe~-?R(E)h8I(o$%qU1qTFW9QL7sQ@JT2Qsn%PXetl3!7zQwn!CKoBbKi)%x>-hQE)iqtyWg~+<"
    b">Ma)zK6i6Y$@TIJNz}O^tl&*9IH}kx84wWy|5iaEWHdzJV??k|QUVkOlbR1?$?@+)aVO>m|KO^8%WFHE8xoKv{ow"
    b"+ChYzp+HS>Q2ajRl`hpL+2b{bWpk7>oX1pZ8<o!c*B<2A`tP)XAwOeR+`o%2MU|U_<FX3(Z%jB9U;(aF$sjMr0W#"
    b"4n9q&S!%mnkZdwc!^cEr&*vXxU*QQ~|+|EhU-l7Kir#xEPSKm)?E(Q53!XBF$)z?JRx+re1zF3f-)2ILq}DVHKWE"
    b"!#=?U-A_B`ZKag>EgMP78cIh!B~?<VpD)11f*S74(TH1>u$kC$glGZpg3-`=gE1^=GiH<%3vH~N(>QWAV}2Q9#G<"
    b"_36+9ggA7(EA$L`}`CNRr>@kP>sjsre(G@nJK~srya?4h^O;VxpVrG=cs9)N`&eI&PQ;H5~M0I<qXFQuM4h1jgVE"
    b"*2}pzqr~u0A+5oFt-dq9M;fy938N87B0?0#B~6bC*uR)=@0yFH35EtS1-Tu!oy`_E+mw%?F43dSEtL3X~HTB)x!O"
    b"Y3xuc8PPJ<2oK4w*0ALiga3=#@fPV3v|a;SjJw%8Cj)|Pv(^meD2mFGu~D!8+!?&q)dary^%HvCqrhFhw6|srH%B"
    b"9jye)xVn%dcbm)<!}LZsoKIQpqejc|lVQg?vW&7s+sP6vKX+uIsoz7io8Xl6)Znjm0jP@B{A5`UF8TSaSg5`+>j)"
    b"0Bz)b5mP`r8@c1%F>G@{zN!apnC^H5!CuRPbsj-;U-58$p)`-`k4g3gkjQhGG{%8DLRj;>*!kUag=Rb0wFQ#z?#7"
    b"#4HT$5m2y-Fr-c(w_Xb8Bv7mEd7C^8Z!6W~J1a;EZjL>_K-*m`mcAw_k`QF-Hhk3c5^N*FgH!+`qEf%VzVcGW=ky"
    b"hu)v!v4WBCg5(r9pMmvJS#3n0U>*i8){OXx2x$`TQ?j@0IVQL6935h&4Q22bTn0WZ!T{01$2GySzL*{LVeMn<?U5"
    b"q9Z|gJ=V5K6TK8H-M)**?&zC%2jDt>C1yfqRKP-sfiV^`8$k+AgM7WSY02bURjI}<RIAjR?4YVl$McVDRIZ2Qpwa"
    b"++aNCbkMCXGf{s*wf%&nP_NF0-!<;T!0=p|ND@9lG^0=i%D)Xl0oCyEQe2zH1!%T3iKCjB};@Q;Aww{85AOJ!-%G"
    b"WSCNlJf;$jf2mnIB}{iEWMEQn6$POl8C>pr~jRyZo?sQ83hLeRBc^26U)k{4#|ti1on?GMf6lA7=0sH5ktc9@mVX"
    b"(L3|dWJ+5za&X@guIDb*T=<Kx$0u8OweYnj>iiG<c1_Iq0?Ro-nmFQ-`Cpt`q9<&~B7l&amhzLB{+hp*Yp~^3v2~"
    b"Z!vxaFBZpHY<X48^dIgrZ;E?%os0LVmZNQ~VfH&y3+uuJhmA?hy4r2Zoo@ztCrj=`rh1o-@Uiq!GAtS?VH=O5L`7"
    b"cP~M3$XAS({mX~;|Ipg!A&Z>E?42C%g1Kf(@^Sb`A|MF3K9)N>qYLGUGI*#QV93}@cVh%hK*=M{`5FF56H{vt%LB"
    b"Rp>SN~KU2_u_??9L%#HV^GsXH;L$P-AMWugs5z22dp+xM`~t7|<2QF7`!"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
