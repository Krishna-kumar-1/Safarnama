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
    b"#raKX^>GlnDv_<+E*`ROfc-m)fdmSo41ibmO}OH)kJp9X?V3iL^YV=EG$MW&EP>hRn3&wV`d5A@59*40NM^V-YwQ"
    b"yP%CR6OJ(srWsPaYcJV?{nuxZ+D70avbWl-Qbh5l2hrrz5e1{4QEcW~q%2<cAI8nVXm4t)q3BKf*Z(@VQZ4ieu)g"
    b"sY7CK5ALRbT!ac5xAU(*y9TpwF90v25@T`;d#+Fa8C=K2uI8+C0{eJlp7qJyziC^#>m<96?h{XV6lJdyn2*Hm+@J"
    b"C7Av}CJeOMy+uPWJO+&IIG0vGG-3(y-){LRq!^;H%p+KZHXRoe|{qPq4D=}GkT-6}@N2Jb@3+yjXccRv!b%fYXli"
    b"&}R<-<%5O<@9FdR+N#oRFRs^njR8rK?Ef!T*(M5L~`cpV|?bdCtu+bJ(KP@Ir<8j7!!G3bSxfm3g51!dnmh?!sBY"
    b"m0MuXrU0GG$+_r!u(^6=-j5N0)JEx=L+tpo$H(3fb#t4YLOd<WgiBeoxc6=b3td)IW|H6-&C(t<axy9dWWV0qhS}"
    b"X3oa&@PA3f5Hh|S~POWcND;0VE50N^$y2Wr(T?fe$jG}Yr6Xflzo9hN@5>SH{K7hCpr-6f}NAQ&-O@Rek*>gO59@"
    b"e1{C`mxi`fRidR^oes>AtnJ|m`QeeV}}xT8LMUKGkmJER{LO;E?(du#Nr70#{xK}k%d8zp|WuNGCM1f^jXuqSY9$"
    b");x!T=Uukq>zjKTLE$@Ooy44?`qKZ{KZAhjYuJEdSkY`pY0@v#z4WfFy4{d?uvG);2;0MJPt^0HLvuEWKxr6^1J#"
    b"Y}QVmUQ)mprh71Xrnl+E1s%K2i1IuS<}^MI^A$()`VN#2L(0CX9u1u!6UP65Kmot#W{@6vz@f20M0k;8}&rZf^Z<"
    b"$;X0+(*RSp7}?GnCQd5FrYEZ|%ATW(`Kn+xb02g9*XxXseS8imw4h?qlxU`RobBI_D95Y4KCtx?-;lh8&N%R-bIU"
    b"=Yx%RlJl@w|Oey5EWHXbdfN<SBJC%W;_EzNk-<&;#_RsFn!T^gb~)a?z95HsA(@(@L|V(+NrZbyVRYncC^VA3r#s"
    b"*b~C%iPN97=*mci%EVa(fazz(h=R!_b)@a6MHDl#b7~iEf;8tX1%nf2N7?W47!!9=VB({E12|+rRAIk1gB3BYf&e"
    b"!0_@Dzx4E#3mgQqeuKilYep|BLP0jwQ0qs>OTh~W>h%a<>!c=N7|J4s4wE~4)gaTO7y1&PBn<XWL{3ZmKC~<T#U^"
    b"Ov1(g3F2nGwjQj%#>kMHA7Z4=lH_bZ=}g*%8T~>UF3urUP}P0A#^AKkMh{STvzrGe*jOY|u9mCVwevjECY0(eHOR"
    b"%nZ1lg3ekKn^SQ#S%csw<K?NN!ung!=t-<hqBhy^5KEhE#jCo4QckMVx~JmXV~5@ovCvVU{*D5(?2uIGh%MOlP)x"
    b"9WmYVH0ItWjYq+#`*{}N_-$}m=rDLw)}vtD?lE`nXgkpP&gRsDSr5QiJ^e<c#9aZ6I^6L_68`p>r<1%^#-KyJ4AA"
    b"S{nEvBC{#{)fqlClcTKn+0^M%3H0D*undIypPGH3G>7zj!14b+Uz4*pziG*V^3TOy{A%xYKFIcpZ<ZsmHPh%BW#O"
    b"HXX&StLDl`H74x8CwqA}&nufF)-;@=8gmDNA&rv^b(HX~4?3Z@efjVIC`dfWu8g4``{&lN!ix^JV!+c@gRF7l4Ga"
    b"$LRnYv9$xdQHid>ma>==sXZw57Te41a=_hfdEJaOl0>7)o@~)BJW0${kuRk1A#^HIMM}|D<u}>upB+(z2N4*j?Xd"
    b"a*?*1iWtICqHVT=?s}rAD03Ae+nBrP7tv3yJd9PY7cK{-!P1_T8<-3O9et`_Xom8`rB!C})O@F>^=O6&lX|ftq^m"
    b"A9cTP#oRT$Nq3Wjp=vq^!y8oO6!w0Zo09A5CrnMgM$ZS$;CblH5rO`5vmkH<{AR<^OJT#-&MzpUgWk#<h7;K=RSQ"
    b"9XS0n7>o>g7+%n8%ftQzH`k&N(X#Be{BO90Zbbdn%heVI!Xe|sagUCz6+ohoTTxXz7j^{cfcyM2EYYKBXJv&F~HC"
    b"`^!<9l?i!09efJh$3uBe6i~VWp@`P$|hNbN({zO@?ja%U}M^O1(%u<xV>qvjmt}CFOJ7HIyfg0CrFrXTubt|CR1<"
    b"u^J#x?tp8!@iyvPNL3;wk_u04K%svSQar$5h}EDw`+Uq7p!7>3$KdAjT|DC9uy6ig=3>bF$g-^A8wzrPY+|2G47@"
    b"x}DXrIHoC!_Vr?%-cckG5Ul=De@>)xw?8(bk6tB{I<#Td-S4@N2x)NL8tol)&0oD2I%Qh*K)-N}2tx{%%>68v*Hw"
    b"rpv<6DwBznP6*w68_aTm@#BQlium1hdjp~r~yI6zlMqi|tHTCwND7D~^=GK5Fmr1sPp(Ze6Gz<kX*Sbd`TA7I~?e"
    b"7VyI2J&ct^Ao3aZpoNsavj)uRlp<~QFwmGaczzijG*(U-(fb^&Uyf6#G_WB%OW2-!jF%P6fRFBXG>0{DtDAs^#Gn"
    b"t3>@u0oL8o-%vQm|F2Ynq?5o<8p|jlr8E7ks>GtL@dKEw=)5HRIIU-`=GFVgc3xtM%d#r)Bj4f7-I$>)aV%^K{lA"
    b"d<jO%M0{#ZTTF3xwC_>mJtm%P-+GN92M?U{Ozk?ueeld?@B!&-?h<&tLtMgy6*#5cnJ!!md7tVuBD20#UP&rg^=2"
    b"7Ag%_ZW50Of+r?AaMPIb&>XqIvP%G=D|y1&RGzSJgyvV0hAZh@cvHVECaV7%Fw3H%eZgSHO99RUXgvD?McSjb%?k"
    b"(8QIo2ci!}#07NAHGCKdNg=^N1m(cn+qG>oPtQL$oiVe7}{CYE~+KFM+7-WnMIkx*0yT!~q%I3qO9q(_oRvW0z5P"
    b"MSweb>pUqotPygiC~FU<FiIG)OuQuvHqnU7+@;Zh3d=+g7n5<6jQyl#0!|X?&9#{4k~J~yTfqEP5@N{O~9z!pMO)"
    b"p0;vs9@c*`BOUby{8I!M}N?MjR+M^@g-l==VQd8@#7=HmfpxWu|&{ImhLS!q~|H3@5f!jGlt9$MXovJ0N+j>ns!S"
    b"K7&)pO<dBMUWokf&;BBgx=S4dK8A8XbHUBR$i3XYF5vhD#+tU#lZ_k)89s=I*MzBT@#tJuhy_h^JxzPNgYcBaPPr"
    b"o9vUlo&+*XX0SDMQOD4yYWq$y4a_$excWU-$TDGfiEMt;7fcrjpRdC^6~}s~FN$+uW%)^HciX}EJ6fk3MA<>0odB"
    b"7{8XqDjvG$7%DOK<+B(2k^eh&P4Rj%jb=Wr_h=js4JT?z|)O%9HX=D~5ukm}#wr=29;K%X{KXK<^!RIvI-*)>Pko"
    b"ko3txcu`(mxw{MYyb$c=n8kOEY#bPeJv{63>Y(SS{^4Xj4I}a9oj#QZ3P|DfClt8WzWN@vED$oKYQnU$l=Lv?)(L"
    b"=i0{=NpZ{<<_rA19wu*7uO&q(#i8_`k%-`Wc^RzA5#j1uz=lK8Iakt-ONq>nC#uanWE#Fa?aR;|eN2`k8(%M=`>M"
    b"<V{<+B`T<u9IIV$>d32!lCx8~`Nh{@dx>G;H^n{^oZ2|H8OHo$Gr%=tc%Z<J|V7yJz6XqDoL(-6-DTH<(a2H&nJ("
    b"k`jx$HOwdoI<_dKfiushqpB}v2eRtUw1~S(>0x};B`D<_pbtBSi~}QOFCow%8;K@QIq}{5n+WTIqw2-g(h@Sy!o`"
    b"zkBs<QGt?EcmV(TuOaW>)SP=EG(fb1&h_}HZBY_+-S3+`gLq4c12s>xaN9S=FkOSGbe{g`L`7E6?`ak04(fFA)Jt"
    b"g-Zg=sMhWe+1x@M-jeoOBN4=5E>yh{#cQ6Lll9WuwqOWw@KZpmGohvnuG{4omc{d9iNfysWT&>Tk*h!FhLRf1!w|"
    b"m;zP}a0T@{>vTQy70?04s=~@Z61L!3(>RGMP7P~|GgD>BkKwJ^^G`#4hc~Pup21YrP)wplAU*n)v^3jbzKs-u)^^"
    b"c7rHwP1@GWNJEYsDh$-z4-CQKERx#BRx@mwAE#`7orBt4Lr-#n823LAzkIR<y#U?8RnzCpWk2cX=>l@jVZc-){JK"
    b"8~)MD;#GN#gUC6tl6n(#sE5nf8*1RWeft(dP~jO+*K?i^0>}SL_FlUGS?o6d7KG7%yW7?xn_D7hZ!*UQU}|MLwQ%"
    b"d{(okHjaix|`#js_o#v;uhE8f9is=(=@-ToLJ&Fvf5_Qlti1}R`urP2q<7<ON+CzI2_AJ4ggkb1-7q>`H=iK+<iV"
    b"w-*X$;76JB(Gw2glo*KQ?Rs*85`(Jk2il>s_M!LIcwZ)h%?_RC&poj*0VF`J_pX5IN$4}+3(8j%#bvol^)I"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
