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
    b"A*Ka`tlCw?KE;Nh<8dBL@WjY%#A9-vQ1@98)P>ff(hLP|gcu?D`UhXJf@S>)2wYd&<)ij2rky;LNH*Z}&?WHI&41"
    b"Ua7BtC+O(B`Jd+X8#rGM(41JoZq5m(C?PzBy3zuupQF_V#z$62JL!Uw1XA-OSJEXQXnG)3j(<(A<=!oG%A9$u%I2"
    b"*Cj%q6|{!sOs_}MdUO}*JKOuBy0V=dHkih^kW{c?Sv&t0V;KCPVp3?r*%X?9ZTOZcTYCQX!Ue?=xrIz^rTYYi|R7"
    b"9e^QGdzYwj`c|PJSzieF^SG!<stMvbHo)QQQFu+T1@P88m(ja{Hp@N}^Xs1v=pOK4cRrsBkiUU8JsZ~P-G{OOg6+"
    b">|)?Jq}BY^w>4k4FuP&`$hz;r;2BZTF*jDq_bzfWf~Br3T^Y)Y+f*)~;qnkvt8qmheseIrA}P*u8)`-eg=n$s1g#"
    b"i8VWL5o+zN{0eTb?A8mdrq~ozP_M&N5o~3E8j|0~6_`_bZX;4oiHg*FUScAuoIKFc=|H%Ni_)Xsi+kucD}#(yM3#"
    b"Puhq*dvNaXk6<bs2Psw;*~ew?%C`)-xY&!z3}UMm08L~VOn)?h2sB=E@_#hL1!wI7THjD5;!uy*!EMwkrL(Q0KeO"
    b"@MIYGlLH+mX3&WU3DIKWp&~#c{F>!ic7u}I@&KS4F0*^Pialh_R2ygQBnO|JcFffEs1?jruDbn+ya~uwL1Lia++j"
    b"q)2_GzO!A4qJyuz1{uN<W2=+|OJjZkb$W1(UKIgE>6iiXaK_8w9NGjz>`ghijED6$v5pDp@Q*hVw7_bSnEa~anfA"
    b"f4z@oR0j>EAA<RZ(6Es`HA>^ifU2J271aY;@6vzHF36Ol~<JOq?v>f1}RQig9(qbGB?+B3Au`%@qfFcRb{e3kkE7"
    b"io`o;UOmSBureF(j_<-_P$CdPrqmE*wiGoV#{7RXCZGsPyye}gQBW+*<tsX}Jk>%m?_ukVTHI7WAEPZ0YeY~hMcP"
    b"D}<Psz7LI7-;NbHDoVWK$SdW>zXm1P{aVKjFI4rJ_oZZ^LSC9EUGfi?2Co_Sz)f5#9h%wvS^LfF|7g&zg1dDleEA"
    b"SoT$0%3+m-NLxbfBHEd-^3|69x%DleeT^c^%>osGx?Z*FB-saHzK!xB6y(;TK=}h7TRoZJ6OV^TQ-Y1KCvn^e(aw"
    b"~*E+sUZn8!%mGPQSKe}z>rH%zPm5q2|$0Q%i6>>Mo=V3rEm^_+Q*<iHm;XC051L-_r&JaU^*V+O|x%@VvG^cV4V~"
    b"%T4U9M}%@#hXaAY^`L#geMf?;?95$O-0c;$P^ZR?HaGDoQp~03y(H;m$lp?<Be{IwfKgk#+kV7cD{W=K6#wjIz9%"
    b"Ncl-O2AE0-5#-EjkPi1oid>qTQRiry(Z{@%?W*b#lAx$-OY(av`{Lo~?I4I*UW{tKma_wX5%gXty8U2N?@N`3Hp5"
    b"9RRs)bN=f2}jT=jopHOi<V#(bx`38_a}a{VGxG|3;Bb_}QNi*rS=k22+j+{5kmhB!_vH3pheI222F?V9q0oM{OBc"
    b"rW6dN{RW*u&uxu6t}_1^`*D`L*rs~%-A{SFX@O7+WSn#taJinAgGl^hrpSM7x9g^ExE3jxFKc|w8&(PjLAfsi#~x"
    b"{0B7ujI7({&;+)#%pn0OQ=TA;Y0Bx7d!zu}7k{ANVMzW$AbI*wU1!2BMOnKLOmrGpS*x?|Wt(S?GS{SMGYp~f3m5"
    b"5A0;TqT}HP+WZ&M+P+T?L?5b99Vz3BLf=njOijUgTn62+M3$o$1^El4)RxsH6<di^3iTxkCC`jy$zD!-UfCVo_WO"
    b"hCKXWX&=nf2aI^GT6|NmeJL194XZ2ID`}Xc%JG`_Anu%i#la%JskYMpl8AcFoHeMzCbRrM(nj^g*c9LJuv!F9UzA"
    b")BT-R}1s#|>EM*JI6M)8lMXQ+=?h+UVZVXY+Vkx=84`XV9*)=tvf?r*np2tua*quZTL*L4^uAn;VLYGjXR#&<&Rz"
    b"dyx6D$zFbDffR5^bOD?(GF<By|=UcBjVw>>2;h}B0UO!&pJP8oqTM2itNK^Rf`P~GYI+L5`(dLbt9P<d7)Sp-Q8H"
    b"o`H}YJnQs@)APi#5zlsPSs?OOJ$JMQmlSS!<K6TM5(j{-$$K5@hc$=J}RazsBtHBBdqKj#Zz~XL?@QL>pNzIB1F$"
    b"CFZQ#JQ%p5_;LQNVN>gKg&-@hfT_!ar)NH|Z||O_K}i%<6;fp{MPu6c|2Tr8w~AA??T)mL{H1f*@3^x)sAo&vtYs"
    b"S5-!nAP47kG|-dwZ?xSPA$MERg(i!fYU3rs!ipglT(+XoiWTzm6`~esDP5BgYf>M0g^t`<K219P|4;!An=f!$p}M"
    b"LJV&RbX9J@S)OZsx*D-M3Q;7W3^S^@~n!nUUF)jvuf1@FwtLP%-SYF-E3X;Qh(I(^G`HazSSkKDEAKidkrQ-k7@P"
    b"q`i=C~Xpmro!|SJzsQ)43FtJ&HitTia)?ljM}S&({NHXkfhykIMNdCJ{7BbS`<$L{sv3iXK?7wHZmgS*$TJ&9y}p"
    b"N`i=J)WWei$WNBV6-J8G=K`UW(8d(>MPLV+^pxF>T`z@?Il1Xg4ph8$ZBw1ulFL0f2!}ahm=%5XA1^@wwMO9;(?}"
    b"6s%hhAZS9Ol&Q=aZ+X*TQ#3(ty*Uzqu9g3&-OXICHA3pAEu#BrV9$!4l{=ni2~W-p@n`IGN5cz1kH8HvNC6Z6nz6"
    b")J5yVOJdov6y2?1@et^$Ron*$916_oFad7cdOn2J4w5;7Zc+cXd?b6{C3S63{d&r^@fS;iJG$vB#a*#z{IjInfd0"
    b"q>|Dcykh|5lIsqFM2b$b{o_0l}IyaYt3MAR0$h&u^gv=%lnQ6&t2R^1sx24u(?dJ^0@OVh_82B-ce?%7Q~7~XDXn"
    b"_p%rld-I>jf1}<awX@x0d`|)ciunphTkS_sO=dd<0=UC!_`ykGbuSJ>yi=J^t~x?(34EuN@HCVK@kZhWE>X*4xm7"
    b"KTZ@#&;bu6KtbV^77MRA^ML024&HIZn;#qp>CUw8Uo<`Po1ZOCWish?KHnGRY->g<NhwX5+H0{pOIZN!oNNbNl&d"
    b"&31Od%Emizq9lM#!jKs>GmBUb34_UdmE}IE0H8m<?pJ+6Kl2f^2{L)wmuz15j$%??~Tmp!BFJdMVA5ct6x8oi9A$"
    b"2@H8@O@~*d@S_?`fi=N2C5+vta%`ZEsBDbF#*;-BRC#SV5l=0$X7g#ivZs1)hKjlZI6nrE(y*ncR-IkA7}-MHq!t"
    b";jg_rE9D74J$fiJtR)5pFusm?!Npnrn>mnRIkE#hs>33}(eihZ?#r*Z!JYNS9KLlNj#J!U}0iT^k)u5b+oYv2hn1"
    b"(Ge6=+MBz50Wkr{!lOK_ZNLF;P!9j(2B(F?P(e6sloUzqsyk^P?avbI|EeY_bdo&gEUmqmKwngw7pl&T$q>WtO}L"
    b"q1He_4>aAlQLBI*FT0l+bI29>cFQz~HVIX(IUI0&IIA>j-Ft8O-z$CbSr6$H|U}t=4Y|USpbX+!*FFCPRMe+{q%U"
    b"(nLzMn3?0S#AHHE;bW1{e$gtbMARx7Y-21~NiCfAkaI*4u@xw<ywG?Dr;38eN(&?`StYI9oy7rD=a&H<*`8$93ZJ"
    b"Hn>0ctE6<V90bcDuzpM@uV~99j=?JG{OQV#|LL2KS>&ntDgDDk!S{!VaW$UQMY%z5c$V}1rjd5$dq~2i6wTq4BY^"
    b"<x*Jx>S4?iC#W)m}Y4yQdj>`YR01x<rxZAwZehU#tKIiQ&0fRru4Zhzx_SmN-!hT>{U7s@7hzj0A2`QBy}47I9?B"
    b"aLYd9Nhq!j+Wm5w|0ZI1oAsrfDZUxViwrXJ*9cbRVf^wssq<iz=T`t9Z`uZwxsPyrlv=JBFmSww6p#|^gZhobCC="
    b"(Eo1jU5QQb|)6KU8W!Dq7>HXWVAri#<eT)NU2nwcXlI<%yQhb{SSEhcTfNhJql1?L`Pv1sF;VsM)ttr`aGqRK$z)"
    b"|QA#=Gpz@8eAzBYyG+EViZid~dd5@6<rOq|qMHcvbG!d!trDrJ@gJ{X(78CQ-OvNu1U6y6b-@*`{)AlInKQcVXb-"
    b"I8UiqF+leE9oHu<8fzrodtNWCYl{<G2n|oJsZ8Vt0dybzj3sWxRcdqKx%D3LtLdt7ILhvdiT_zVN&Gcpn1!Bwaf-"
    b"+3Q5ciy^X<z9wPDXQHYmE;qiOW9bRdUY?Y4>Mc|@--#<~Kwf_8X#_i$B6Sk1YW;Ls&hmEblaJQL78$uQ<q>M86&P"
    b"o3oAkOx{{_v|@q<L52H2`6+>pnOJ)iC<b31SOO0*(WB7mQEFm<ge36mItH3amA+j{hh=nM71zJ3SbxTarVlE>TvK"
    b"z15%2*x(V5y!N-%A#)T^BDNgzAnt4q}AMO$NJ!;Fvh+viQ){23SOy8<=_yP|voeI|9<^3>I-tH@OZLBSTm91vHk`"
    b"3ImPANxtBkrGYiuO^_<K`>&txzu;ehi1vcUz4&Q7B;V%#{ov<Iv$=MVqBur~1L%ajtis2%xz<m#7kdeQN%_hcJ<Q"
    b"Y;7d<NZ6jAh{#-w#P9B628M99&axls&*H!}c9LX(oBWHJ&;5#om*@?t+i{%6K<BSdplea2sjQh<Run)Zw4v&la)="
    b"3LRYxVfUc{3fdAKATqamNAM}B>(rSt%Ohot"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
