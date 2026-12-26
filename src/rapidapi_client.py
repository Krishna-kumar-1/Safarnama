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
    b"Zvd6av%kPZ<r+S5Ip;x|{KiOgfB%PcJUnGY@6XzLXiJu2T61P9#Shh#*Cjof=wgGcgyY0O0SR12X1+<^DL@xVZiA"
    b"9$<_W6Tt@5=T08(D}Dc;Gsl7<uUOwEWx&&0KyAbG?HJ-P%qo#*!aISq8U2Dr*})?XV7MP8}aSC|y{nKcZ3dYV!-`"
    b"?;EF!2xC?H^=8qOl-!gZ_tM_k>Qz~sVhe*d)%0#-0Ljt6gQ0`xtmxptehK;SR?bp`TWF^742czy<}?+RDTq}$|t8"
    b"LXUwc@TPV`ahi8I>YT)PH#)WYh42Lsl*3Awzkk^g-@MQf(H^cOr4^t&e2b{RoDK*&PT~`uK+tfyN8_^{s=<dpo3#"
    b"i+pJJZ3Pr6YTdLH{%zWVbJ*?su>ebT*#mmx9FQ!V5i@OFO#$tR?pBZ%14F7F?cizMJ!Rk3mSfS{)x`W7hm7C(Uox"
    b"8bpsbT=R~DaFX885jNE}ew>jWHS~J&8jAmp&5zcQA~ejAKzZeUU=Y5%G|+;oQk&>x6X;lL-3>1MJdIA!yx62o<6Q"
    b"6v!?=|GlArm8BF+{rasPAu6Hy-(Dc}RTT8audfg)9!zpXs&JEkuF1}zcLQ-`<aH7b)tKrjC)ZCwSjO~vro|I@i%+"
    b"<l%R-d6LZ^+{3gQto31XKYfrJtjqYb}O7K{kW;J(<OrW>o?=lGr{I1$)U@uv&+9V@dI54aY4;o$UqaR`tNygLdpj"
    b"Fw<Dkd!sq{YZS_Ngp77{>(aLB%$CNSYX*^~>RMVG#^ED9;@qzs27|#P(BGcXDavRAupnYP^-bD0&r0kz!tk}1Nlz"
    b"+}^HVkTHLP&@cLyY=xh1S{xaTn%eH>H%!2)Uu(mk#Q?5UGz5d2+=D2K5yM&q)9Mtk2PM@dw926DPrRg%JX&|BQYr"
    b"M<5jUb-<^b=>0%Fim}rabc2>#Z++m<-S>n-xl#1Xjfew||GgKDzr^kitfnL%Jjzta++0**^{+`W$ZnURsg?OH#bF"
    b"%5<TLpqf*t-GH8%f{PQB9}?g$<kuogEbAOiy==Q#1~8Q01QfJ~n<sCFAzi~AP#WD45OX!4^Q0}N~nv3HIx`ti|1J"
    b"HP&Uxn#r)3*=HsYg&JK=l|Gzh1lTxP8bKH3=-K7a#cI)0+ZQiegS1;X#JZlIdk*(ZmJFkF8qZ{jGc&+f77FuxoAS"
    b"BRsZ*U?1$~lLY^l#`;!!G^|Sly=v4iqaUg}+2<!7gzCF|;;RVt#+fOfXYv#k-a6D=f<z2x%b71>3<}ja|8PAA{en"
    b"z?9TptG0xv73vdN?QH2`2O-uk$6yRH4^`sIX2UF(K8p6{=%S=osfbDt7H<B_L84ypHiu-Km!ln`^t<vk6~NY4WL<"
    b"39a*I%bHsQ-Bj|IKlYEdQ7G}%MX1TxU+hMD4QaO^PC56pe<CYZzeuaV1uE+pB|uQcO_ARPx!hvRkULtrsPu(SXN7"
    b"o94o~Lgm6#ssIDhN5i@vr0a#-zwT*r3cCc1GTI`a7sib|k^{(aVTTSrzNOQLP`q_Cyaj_0h_L=#ps;1z%5h)AJZ+"
    b"!ZYBYSL&v4rfv8?*@8*s9mgntv3`jwTEV`RvXAg5i%`(bp^{#;=kxQVR4S|)1xA3Fd%e;P)oILxwd8GcaMX&m(z6"
    b"+_Pu=8W~A?i;sSFfuJh64zQY}A4#_L>!pQrJkzHe+XDxqfn{_#&Ps!F<ZNr%SHKuZObLM;C^l>d3nO3t>1Q^f&o1"
    b"Cg3zEkf9F~lEn*A@+^UM78zu(z*^+_9q=)_F*~Xh+@&**!TlWTsR0D1f6DL+TPhqqcTpRBLGGb))P0Y~KuwDhzok"
    b"KkP`Vk@(h6dfepCHkTfoC#w<{FdM3Ig}bq=%EL-Tv*$F^wDqFt#FqO`YaAE~yh!6h#n6q+RgHZl2HNXKC!weaRHO"
    b"G3URfQ!bPk43-Z5iBq^MxHNsDO2I6E?44I29aTRglbzioJ~Upt}gbzJeNy;T(ngx%S4F|zmUQ4sD#fX~f!s*^G1L"
    b">*~Fr}D$CXbY2FlD#caUPUuwZr%T!RL^^-b=9sLM2hDDD`biqBA(6Dw<=vfpVj!lSy_eFSl}Tn&l!H?A0)Q1fDrP"
    b"t&Lnq3XH!pb4S3H?NuMaYQ8jhETY9qUn(u8yO82dW9)%)cRaOi03s(S<aYf<5V!ao{ANsw9QHh*<2t^eK<%|*|8o"
    b"j?Y=jjg*qq3R@^Bc%^V;GQ*WU{I4feYLRY6R{%czGF8#88{>+7A&g5T3VU1^o$!#V%0bxR74))eu^MMOuj!&>){G"
    b"Ycaa2h7a5@GgN(N>{Ib%gwql&9D*6pRlk>h>Y7LVQX`3e9F%<koyt@QX@!twKe|4I6&S!KnVtg9I;RtwIp2#%K3<"
    b"lEl*jhs*W44{TNL|>n6VQuS_>#di$g*Bn($xFF)sbT-CecQC<0`9Ua8f`qVnb{Rjx7rHe4Fi*P93H5_?viV;DgKX"
    b"V9`=ot);mN6;_;XHr`h<^b!*+q41OMW8OVSnGDdDTQgb0hm#H;iwcp7%IqHlX^w5QYyMqdkfmv&m?~>^A$6?Sdq0"
    b"(ss<pT+etUPd|G3x<8n(znb--fH@~)|Ul~Cn0;UROYQADdEZMg~kBeOYFspKF+r80Ge)_6znL+&^ev1$%P&TC{>K"
    b">B$8k02B-(W3F?8Tf4o0Lng@Bnlt+w+`z#}qC{m1O4W)_{nrD^q*A_;elUn($46NdUNQa;MgWpGp>e;y~NK+metr"
    b"FeGp}FFtnh-c05n+1Y2fqyqb&5Tqf}$E>!5EL!rX^i$O}2Esd@YUa4GSoG*We2770xkeNDf$I)In%A!7LL|7+{=)"
    b"O#Hf^*AUAUt+@TuP4tMauNp?n*l;%U1at-3~%C4dw@4)VAgR-pFU-O-lOL`Y>**1+b1>A5P$am*;U-Np4++n&ci>"
    b"W_XU;jb*SF-g(yE{%LTYaUV2F0a{%cTnncqGdTrcIj7@i@~5G1`@0U4RNtOXkC-GtO4=ryK>FaDJAX^2QrpxT%_v"
    b"ApGXB3#k2X0|JX3_hxeIa7cABxGpeka4D+kx2892t5qf)7o&WvF)J&I$Vmzq?)}#SZnVA"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
