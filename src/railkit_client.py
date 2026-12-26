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
    b"?f59K08U=oUV*knc&jRCCHdEU6SsN`{I6h=o*jsYq)PpEzfFT^yTR)^0=BY~aS1CtgbgYe-6~O|+uXuY>ZvRgve{"
    b"^1bA)evz*JT_&&<J*xBMCa#w&aygN4fc$oc7-TL*FvEaGQz`8Q@fcT)SvYM9FoN$q4dP5hHp^hqbhHc>|G8<6#2F"
    b"}p(ICeTP#?TAJq#k++z61N<a()j{GX+l)Y$H=dTm^>?{JtGVn(<Y1EtLKCz5f~xDRWfs0JE`GN(KSmaI)2O}__@C"
    b"N?`7w>Tn>y5h8E;sY#n?NZxCHd4T6-Yg78tBzQN_?M14ebG}$m9ZP+?NG{AbdTh}rE@hTxwUZbZ|@rgrKBg5OpKW"
    b"#;f1h@!Gfnx;^Pn6LL75Vsk{znm;Qbh(SW&Nv!*=;7Ka1Qdy1w<G@``rjwf}7=;&-gd8LeTXa$C|~YXNu@$I>889"
    b"9*6rXf8g)j{@ENo<+)E8r#2uwb0+QE2j5I`Y8zC}`8`WVCqfZO-)R2;(wvpff>OZ0`8uf$@}icWuxy!TIw@i^HY6"
    b"J=5|wdP_~CNVnDtAHP2PKboow{Ajd&$ySM?!0xm!gy7s51>7i=Kjt<$Mho}Kw7Vz7kVY@My;&Y09`Ie3unhQwb@P"
    b"hA8)75)Pk*%VuzA5FraeD17(5NT^eiWg#mG>%#W#{=;O2m~CVYDe5yI`PUv<7rU3huV848Y&rT2uch<0VXdA;iSc"
    b"9ZoTrn(b&<eNOwEGPCH3ZzfO5sK=le0g8JH&#ic|Qk*miFJ)F<+9_V(e*(YZg#1dqG_2Zv3qz7(K<NeJaup059C$"
    b"-o%wdJRaSHrbO{lBTJb^p$M6rHM`;o#?==A1;AU!uo{YU_}dcfONb>1565$NZL1+m4V5r&j>@^M^L+-caoSYUM#U"
    b"z%qKeS2k4gX<<MRS0xzjBCVAXaZlMNytRfoo5?RY38j^Dkx)D!@$qH?^lwpH$)Njwj8jfVTz4OMw?j`hEmW&WHBn"
    b"+~7}x+}jwe)eCE!N&Xm#LY<0967{1YN6skI(Kp_>n&P)*zbSli)^zOah-q@)uh*13ucTF0lxuYRC8l}6>?-XKeSC"
    b"m~$G(A2Wa8{+i^orfCQ$;#SOv)w_B_aceswph9b5rT8)s_Dh-k%l6t+<#d-nO(I+|Fz}Fn=~n^4kG+I`}hcZSjcl"
    b"WUE{;kulwx_E}e0V5ok-der_{TNnRgbLCg2YYO)<GHTSUIt}E$Rddxekk?p7WR&#YdcU}x<9GF5=UGx)yy8u`~i8"
    b";5D$K$T*@lCh|hKM<N3@|0kd@G5txa64MgAx1)XDjbpn#Ah20ZfuA^AgKiVwcbpH!;(*sHL&z%bZ`N!FCwIH$WXF"
    b"W=k=AV9B<eDo8{ml1V!{0dA#|Qv*RoAd<vuK;A1&j2Z)2rYeTtOuiZ9A?y;s3{m%^o)f(0?q?>X=cA9ISWkpC#$T"
    b"LjxjYs?t<HN?>rBeG)Rl`^bbd?gK9b|It$Wu8-r#r$en~#<R<c|1%{q<{DF9iS*`S^B+xM+VnwL3&zMGuRKA3=;n"
    b"rW6S>s^C$W$Beb8dJpzqlUz;eJ|!9Q^wDz5xFh_F=L=^9nTE15-TNY%*bpJN|R_6tB*E1D{L3H%ivC;Pm!DcaeOg"
    b"h%GKa3{Ox%t{w$P&ly$WZ-r7l847vwQLXJbTu|X&TVT0A|sz)H^x=H^{qPyJhJOcQ}1D6T;GHgP*qg0>^8$y7#%{"
    b"nwY=hAMrcDm!CXUY|6gT+nt>BRnlM;{u##`iT0PvtPb9q4@0CSVpdqbjQ+Ue#*!d7D$!#Xf%4+=iBu5ei3^v7SX6"
    b"D9p_kxQ(nG%S!Mez>x`7W87q>@PuzHM&If02=w=8K0rkxY2&86r^QQQJkGd#?H(m$if+f9_8A+}doy}1=+f#ZthN"
    b"zT2#H#U#uRMZMwa@%=ERX9qfnD=oC!v3wM&QPW{P2m7+UO6UDn<=W9HU2J{@yRjzkbCi_24Ly}D`46JH5wa-M&69"
    b"6`0&=qI00{;#to&O@-rl64e9@P-!!b##GVOdJ^_z?k*oi@+r>!5f#=k8Cod?;w-5#C7`Hpm~j)XM{>FXIOmVv5kH"
    b"MvOFcq6&-Uh+E|X-nLfm?B;-J>-AU6NPw<fiE2Ijl3=x9aQ<MnwhUV6<>_=WazT`&MfT~AR@jzp=2vWP8pn+R08o"
    b"k=_>{tj!E0MJjQa))z!O@gHPj<1)MaWHTxuP5&XOAtN&o(n%=$?jRWQDYX8V&wPV}&C-VUS$`b|cVs2wPSI8HU$i"
    b"&XKDGPZ{=fID=KPT_%Wm<;U*I-47Z}hCip}h|DNxFQ@O@tvI%UAXz~9%+e`FnzvT2x6J16u4c1&o*(2f5m{<G-7N"
    b"c}CSREwOB#D7FA`?=N_VgU1~}))PkCZenfn%Uqa*NrybN3Zyi>gM4PhRwf8$7NQ!%YoNm7EG>ZuD!MURPlQA6<`1"
    b";H#{M+HqqUP68`yQBrRb0_ycgyr4chY-R25#k01K$aVTqScn+C;rXdJVc#KgX<~Vu}EHJSS?jbVX=QyL7k(_@d|v"
    b"J<ccx190rPAkl{c!OZK}W25$(4V<?RO!0VXL_HE=w6&`#+qY$oiB@DAcQRMk)4$RokCxQDa`2TS92I@ES<=m4ao$"
    b"KujBQj-1wW{MMpliqMr0x@q%TY+sR1gk~Oy@EeQp|3?p(TN|sEjroBuVdbO8;Wp+q5EQGkxAf*8LZwri#CFXw1t>"
    b"X~#-9adhke&%*4_y;1-XQD~GThtW2EVMxKV|Cr`JZ3$RBB+#Ek+%1i`ycGI+XY31H3b<mPyM|xXZBj{{Rdqmz^r%"
    b"^f7aHRRZ&Pjg`MtXEAIz5vDn-ar{eiFHU6P<jm%Zd`tx=AXFcM=9yl@z=&`SAt78pa<HQH0XUTQ-5T1a5P?Ux-#K"
    b"@53rT)jzP;uMx>Wt*G596Z4YG**SuVfS17W{-OGovNYretG}=GsKW8^QygS%G-tuCKcM3PZpHK4auy3S{%o+4u(x"
    b"oyZ@jBqL2{Cb-~xf+2@&SQP2(Tc(|{3&0bSXvW${`{y#&+vWo8v+L`e+EZX+(OGc(r-AQBaY{LanGM&bu27^vhtT"
    b";A|Agcxt=aMYi;0dStt(og`dM4;eU{2P!1x|iD^#LoF**Nr9CZet)oi^9h4n7atMxLT`8~BJd@O${Z%;+13la<>b"
    b"&@}Pp81`*_c2ZLDEg*JT;6Yklx$Z1qm<j3(0A@kJE2ehuJHXaJU{Q~A;RnkAHNO3G%IUt5P9Z%}Mvn^=V0p{Hn*_"
    b"(I0e5D({hmMGt`lq#g_}TFB_P-%X&&bU=SCJ~w<3oHdNJu(HGI+7W1S5ioJ3?IrOn?ngCMhcPJqq`!Y(+}$&4asU"
    b"U}H7ju<DlY-K7UE@-=_-9MIhha6*P$aI%Jk1n*#Im+n*59&e`4YY6$aAxEf>_unn>zs^j?Y`p?N9DdyAw1vbnxm7"
    b"K_9KtgdqYNS!@L#1qz~<mvhs!tha6-2@iK5G_lsg>j23SSrll7c9NH887zrpTrllYqL_S{<3rjA5b2R!-^XJS-6U"
    b"UBx!BDouR2Lg~>XI*Qmu6ZLy~-=1Y->$|)AofI$!AkN!BC5fIj7NlG>h9T*0fxl^F)(WVq|mwP%`2V$hNv57zOFg"
    b"g7ml`y+xw4KTQ^n+{xqvY0WlJXV9c~5EUOmd*xn>AIg!P7*RN==(l(7yUL6_?wWv<)0i7f(OF2&-~xOotpvls4N~"
    b"Uy0|A8&Ie)nsJAk~h!|=sA+LkSPY~N0fxCH)9Z$?&kB-#3uZ`r{;5*s~K-m8*JLe9n3V<aKhgu7R9e(rO)R}Dfr<"
    b"ff$J#%oe6TUo>$*#FKH1UTHxMi{5R`gTeBpxXU<tE9IAg6?%pTY&C;>N(}wqP>2-g-|}bWNm`CJvm5rl`f<Cy6Of"
    b"E3mf?@{ZsL<{^07b8pF0N3Rw$W!Bdu97VBXkfkSTBW0@7X0ts{~_t%G1EP#rfjJ=uNEao=T>Px;iPC!p2V-~8Od#"
    b"aXvzIYul&XM`eDRSlnS3==QOh;R)E6z`-O!PdT4=(LbueN&YYS&nlD3frHTAqX7Mfh0E1xCG<)$Vya1AJ@uxp><u"
    b"VGus>5;&0>UhhR5ET<AQ3=?5S>$@9rP4$<i@k%?Ig1XF2v`QEVh-+Eo>*T}u{7Y0BcA7Jfh<_6ty@PWUTK`gEy^#"
    b"F0+-dquxivrMdh(6{brh`r=xAYIJV4kHHp4*Mjosr{S8N_h(6RfDfGm`>>ElpoEFLB8*VgG(t;4nj4ys9o@0g=vN"
    b"Op9+BNqW*+&=!5E#;K6($il|1|~8WYS#`|E<-KfXHTa&-Q=BoqUA+(8_5-BT})gkR5oCd?VrKIo1Xlu1$k09xpea"
    b"MtX*0Pf-qpez0ry1^~LXD<C&V;0VqA70)cxtC@c#N)yq6!HO|YTI&ncp&OuFZrVY{Xq3jGj=M%ljF8z{<wvgfy)p"
    b"pWlAlKq!>Bbu_AWNH!<K*cFr~MR?uJEY>s#Eb3aoxVk@^(c{(o}7(xK;t?*Kp<fN>OSBE&DU_yqO0a{<%C1E_)UP"
    b"imZY%{A)S!kD+^c_hwfX+CHgJL&r*9;U<MpErV*~PQZ_V;*f3fl`1lEBAp3sL*qf-5`z*^$!8D`pW){?>zk1VeA$"
    b"M;e&e3?Rv3^EttEwfvc{P-2q1n!a%eCzxaD;{hM<poXzx{3^K=8t{IRfK!}Bb^$Q1)Mm02PT`(|#<dE^b1j92y$f"
    b";9CoMwBuxZIPJ5x4T*rH_Y{h>B}i}@3#y#-Udf+rK@n|C7|wDjw4`R$kq4B<N|N{wv7eoubDcI+;@wfBEUfkoE%3"
    b";iwfWYYFv((D>0;&$e?a?5{B~L@n(s39|Al+GH*-yWoK(KzbYC(lHN$qtnr_qc{-UzGDNElWYO%*U^8QM*vToPik"
    b"D<lv#aaxSv+<+<lr~(H`#s72R~h}58PX9^gb|dgR9r8QDqJ}G~2XWRIJtobovhHmEf}yX+JAL<?l0pBjw_@2!u#G"
    b"Xa%FaOK(FGMg3BL;wg}YeF0a}$t=ho3I0l<m?I7wrPfg@wX+1Z6!0hR<^*sPkTa<SFSl21;wytda~His@SdZEEp7"
    b"qQP-#>Y0xi4XRS`oJn_~@vHG5&-b&pE_``;|ie=4E7!?}q#(Tjy8#{Iv`HD{>tephUK!AadDVVfp2HESU^G_x65k"
    b"aj)JW77{3Del~@$HZNm1H0vC^70JA{&@u{HL!0)n(LuX(|!YJQwEA<@Ou3jH-7;gW@=J`0Kw}F_fHgWyLkFKwA6z"
    b"ol?x?*n}=ihaj8oIXLLM`DIu5<Q%V<tX=X|W-vgJnPz&euiCNDIQaQ%GoRjhg_Sfc_%|`%mtu4#SWCUvEPhMdQ8P"
    b"R0XBOk1S`zo^-<cPg*0ubSf-a;rzvX+huM}KHSQ^EWkdk?eKyqU@5iI-@kO5io_P(*nzjCrwbS{6$eaJ97P;8ATd"
    b"KD(iMl65rn(_sDU%bU!E`VE^Wbo&mP*X$G;X2W~9I~H|!S5Lg<BXP<hVHpaY4;8ulcIZkU-|DdujJARSZ^E9!p{A"
    b"SVk_4aF8=LGzD>G%y&eRvww&%T%mT6yn`rA8fe%E>7aehTj14Si+*@Y^t0Rty<=d*QVDyNnPWdPmu5fCxQy|SyCc"
    b"9tTE"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
