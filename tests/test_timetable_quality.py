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
    b"#>zP2S}~vOICy$G<g9tv-EL~eQ?f;lIarsr`&Y={>Kcpf+`JoX&4KlDzx+lt^9M~5S+~i;^irc$csk*VF0W6?kgH"
    b"!uOe+V*#;t!}I4VV;;WAhOWE5n9SQ|R`0tnf7a6M)vNiB|N3&=mJlo!mN46J2>?7NVKH#iZhwbp=o&3yxGztra{B"
    b"f*r!s3UFGv<?iN(^<Y`B(}sySJ@sNu}FyD^LSSx_h9xsUe-+SgM2N2MKg#O`87^hX(d1E`*th*gU&`$qH5;d$w@3"
    b"wL9>0cJvfDXvz#R56|DzYLb*t*{in2Uy=FubxILke&6VxIsY}NLeyF;2fT#P<ph;KXlh`+Rq?~V+TT(zBOCXFVwq"
    b"*$7>2aP<Wdg-e$JZA!yOYE2yvwa>{6HWBb%*qmXT1$+`+jeOxNj#3An>*yWzKfon)^s%V8?T36jC4hcx}Jq$(7qb"
    b"dUaeZh^HGI$^#AJHac*jOATXOa(PUt4t}i;yI?^3q{pIkp7`)N;{<@BNE}nd@+YgA**457wT;DXpjhcvo4{3Sr7x"
    b"`5EMt#RBc2!?*mPV2Bc!r51p*@Ab!WKP8}bg{5J@3)6uY!7FF?yV|ESd>q)qQ{Hs>`0UiF^n+bje>c_F5%Sy32bt"
    b"*<!ySf8qvdqnaEi14cFJLROd3Pq91G~}&}{3bJH()Xmt2|&F);^#J$_yrW71HMex;c+DM+G!SPMi5%h3O^VtATbe"
    b"19T`-%rus!}d=%g&U6XJ7e4I)sr_>r%ZqU9ypDKLoOn3R}ZI1Wom3+B$F)3KUNfINah*mR;6Ty8}L?gekFcI<Dk2"
    b")PvWr3+g`<r6D7u~=RgTn<S6H1o>ya6`4o$=vnz>Y5EDhY+SQzStPZeH}7&M!NsZijVsLB_^wsM%Wpjzs`?#4oIx"
    b"pVG3Qgio-jm4+K^9o^JMYrZRfRC&eYku;?=0>_A$H{jGo+{8;bRDoS-q;oQCi36C72Ig>QkF{;VNwI@fg65yKIT&"
    b"Zm%5O}Q@PjZck;&niZJZ^E2uLU6UiMSg5<NvU^nb>wCsqO4R>O0b=W6;Lr)tN=ol2^C{YULqwr@~;)(0^c?LG;R1"
    b"2!tyQ#d+!OBet{@n67->IXc4Rt!Vj2E(^2%c4txMdY%Y!%h%%=THn>?`HJ><GfP`HD3G|@ouPyxrKdIsMO)y>Z%U"
    b"|$<j@1z^_IFxR3=Xw)NC1x)eU}8fx=uT70hRD<;!dY*m~!l$5D~oNNEaIR^oT$YWMpQA){VUq9H{^xeBj@?})8Rk"
    b"09h2t=vmt-&J5dh@o!gJ@N9aQJHE4}Iq(u|P}I>!iCZp58XOJ&>j5FJ@JE=;wbn6~oAxpg5B?hdFEUXGeB6B9Zu*"
    b"Z8-jfXJEz|`rNZ|;||GY8tg%jMpeBqYoEdaBM8aiV1^TJ=J|ZLX;G07HDCpr4LgPawMH7AaHiKtwBl_-V!r0VutD"
    b"`Nclb$hQXt9pTu{#;xs>^D7ybB$r1*4(eTfhksi@W+`~8Z;0~3Sm^|kPCO9wR22P>2OWKnl6)H+H>8<(mIHn;$u4"
    b"4T&k#v3b=)UJ)k2gkxuEEFk7k|@8|$7@4NPTT)84(f<Q!Y%*JX1?G)d7?hA*?lKDO=dI?G)u@F41tR6AhS7<g?VR"
    b"OT)VwLr(Ar+et0Y~p+Y5-7D!ZNfw55qR$nJ2r^Vh`a<vYR%aHV-_f*W(mp?}r)6V&v=`)>MR`$onY6*6X`ruj%!6"
    b"+?dAI_S5I^9`~hU$&4qzAF9AY^trV4ap<lsq{&{hd7H=q1dW`Hp17r|ydJN!Z(~8Dy@u+w<>zl~@`HECPk)=;6)b"
    b"M6(a0+6b7~kND{xA_`||@hvK=LPwllVq8rHt<qECA1Dt=SD#x)msqn*F?d^UdQgT`<$aZ%==Qha6ZJ);7`i~2%yJ"
    b"5ptnePcg^Ej)gS`T33itRP14z2-I$@V^LnN12Rb5wWZ_|MhU(n&e_JhfW`b<hM2ziZev0V{+GzGr7V6hPn4zG5(O"
    b"YM5&>1evQtHuAGL^QA2!joKH?h?;M;=v<H+?EWZh_dENJ1fPvC?gHJWptBLF1{(*LJat0PbAEyomn$&3M#sA9K}c"
    b"c(JPl>-@{A`%YbKyEusjtqR)kcrohtc?@PDxF+&1U;xE}vt)n0;i6OpFKT{kvS-%5pj9%i7D9R(xm{fC;)~sU>3-"
    b"6EiDvz&P@Ko=Nt_tdo5%Y;g8infl-s`KGQFQ!*K+dl98blo5t?%{g=m@f+vZS5`wU`otUr28^1u6g;lFa{%rXo(9"
    b"PJ45oQ<9c*!u*6YHthFrTky7EYR?nOE0-_ggZ?$%vghgfSo5j6IOGQxn2m6;XsT<tVC49Mocd4AthKXM=r8g2p(4"
    b"^;leb9Y?dJ?>1VgB4%;fNfTXQ30(rwiM^hP#<Na=F5Y;s|{5m78{O&IAk<yeAQU#81QOPd&sH6Q#{4!V*ohk1gvE"
    b"mes=%{e!~TcZ5$r0<$~s*Uc6N^}))LgsNStsau*x*?t=4(VV<JPe~mNu50H*l<5iq@1jNtROEJdV0xAJIO`(E5MZ"
    b"}-&*_lvGS1y8y#G)`Sd@beNnbjC05Mv;C=f!$9kzi&e6J;E+BoBya4!ZogzKYp~q*kXC_8a1lCm*D4$nF46CB2f&"
    b"Hbikzo3oMQ$U?aOpMT7udHF6Oaa0!U_G1ra%#Cbs3`CXhRpV$5|o{VXO5szvF#NXidm=;PXAv<Xa_d!6@IyL6!^L"
    b"6mUE3$JCbhl^9Y=rbHB1xGK_5gQP&6);XidjH>wAVBqlYi}QKpvu$l8v)fdj*KH;zq?t<|;ydt5C~v9lNNoSt5EP"
    b"Qd#IaFX(F~xl5@YKGmR=!7@uLj_"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
