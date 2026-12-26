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
    b"g7wNjUHk3c>D!;@L4KpzEB*nGt!+Phk<Pi`M3U#pZQrXW5<kpwZ&Q*JMQGxyky@*P{ToOtkhzMXiPWFr+80I#r<U"
    b")ftgd(&W&KShp#1+_;uYN~%Rj`IY?G1nyL<hbyYWX+N$b2&{I^4`mC3G@eWZ6m=sliIW%X?Zs@1#dP@$N;G!Tx$D"
    b";zox%*I{&06m_GL+akQ6gVsVqsuIUM0ip^Dc>bY)?(Ad$7xbR#>=v)LRiQ*?03*cMgI?j&Axs56GJ9mqli~YAeY="
    b"Al+`YWq>z!S!6=5;@$h0jaG*tTd(|}dXl}wu!RO4K(Eq)3eZbmr!|?lWh+B9WQXZZT+%`hB07du852^d)4)8)Eiy"
    b"-kY*-K=T0_UqM!%n3}hqs@Y@BPT?)FgoG(gp+BC*>X2|5{F6%qx^@AzqI7<rZ>~DxU#flEmv17dkmmO}{OY0)I|r"
    b"pg{Q4maqUyhVuWN+Lg?-!?W$64dSNL(pC1g&sky;gK&I5(ZKv}^_sS_)U9Yk>s;stvcXWM*&+7A;_?99|8Bfm`jw"
    b"uURv#s?BqEni%k|;&K`xv%a?sd_En2o$)o6F%IgmYX!UnKW9A8@Sdu#Ph=6OrGEGgB3du?ylLqNuc*v^smZ&0lEW"
    b"2DB{Fc2XBmw(OLTjVn7l_lFKEVJ%M&^$cRw(@kL<7B|a^X30`0;=Sl6bnE<r;0zd(4qc0T%1{nO7GHz0*0p5&upE"
    b"+fO#_H840GCB(q?P+B|0zBfMva5NXtYI}gM{^Is+#W=2)@CG$o5>)zbW2oaqEYagpa-otj}0kJzvxb{W*G&8*trG"
    b"xm*28`vPSD{E#endZ=2q8z1Bx?WmL0`~&Cq_MuZ34Iby+b{@j4jz3wDZ1xp4)Hoy?)j)9Lu5Q{#ib2+zKF+bLYef"
    b"4Y%VBM$77=AkkF6ktFsOHpI!X_UPYu@Np+Xe!<$j`CMM+OSbna^J3#tX%=9~tmp4mW0=GUoFT{R>o@!KQ{BoUKxc"
    b"qe_~g<VRO&{!Itm;~t+p8!s0_8Q*VmGG?!%$CsTCf{Hgipii0qX9j<pA|_&C`rXO;zQ;@O8hs)ZI%8^Fe>c5x`}p"
    b"y6*G!7HE<Y)7D-e}@xFr-)f8F#^+?y?iC<*Tg*=ef9i|#>5@`z?=eaxoy3=7DM>g4{-eLuBlXh1Z28zW$)7eU$HH"
    b"afzDvte!YMM^=GRL9O==5ILoun4mF56sKf~N9hW4oE;byo1AO&9FdT$qr9apDh0JV$KR^%cz<{$C#CZ<L(g35Y0u"
    b">6{Qry+1uY@$2sF6PuwVC?DZ$~XgvxP!Zgyz!WFz}z0C$4P<X(AK^vFSISO!#9vsaE5(BQ$o2-y&UEG+1B4Y0hEF"
    b"TwtqcTO%Xf_PTB?(d^;GnVaEp$ISIDwqgEdq`jp0RA*c<Er(T^FkAdu3RmzRET-XAE@@3w0F;S__OvQ##tCzP2u{"
    b"0o-j$z1?6j5#vr;`F#QRcEq}~2|G0moPu)T=Yf@Ow27n|4!G_XZIc06KG3e(P+2ZqHSDg&qv90&sk;_y_u3_yZ=n"
    b"?4U>F|Praccp;|3c`5~yg3nFpu!Cb@je>rk;ZG}NYu}jd4L|49p*4`=@qGfMz!NqQY9UwmkEu^HklTxB|WPm+nh_"
    b"H$YI}NLNYvLSvVRw?o8Ju4=XnpFw|n&ki%WdQef-70^EFjMLvW3dm-BVSlf)Fo9hf+()qOnq|?7HzIC*GO<TbXzU"
    b"THl!FO}V++b_s&B?C_-UX9Rwz>tJpahYS?<(OoLp<HX)5lO6`JdXGWpZnKB*-S-N{Ed_gNmVjNkci%EYR|lg@W|L"
    b"JhWPBvwKti5=Kjo1SDycilRN2Uh>?2{@SSxUCVCakDk=2qXh2a!+)-E$99*5OCO{kJrt#62D+uq>n}=zIB|l03yE"
    b"P5P8}+ppwMGFV>a5jF6XaqGHfal#3adH_HwGH$N5DILCNxNT1ARO^8J}n3qtbnW<TZm>PAbjv0zaoVqFBw9A54C0"
    b"AKLiTq5kUVT3m&^9zClvlYisV8lWa=~rYu0l)dtI%IerHfcBH4Vd|RPnlLt#Ws3}A43zh3#KAOD%IZ;Rm!VL_UHn"
    b"asfJJN+=-H_>)()4(tbEI!)5cfoWpnc6Od)E<0Q)9NuV#X4-t%kw7z>{*v#%$-{kHW_gh_m9_vPn`oz)6{#gm9P<"
    b"HS4Wb`&y^PY8AY+5vtq2u`GUyzv*@#Ag(2V8p<8n7hF1v*wveX2{6*4{)a+HjlLzdY?#BoE-uJUS9w+p?Nyq=$J4"
    b"m`r&)dF(ltJ%9}B$Ns~|yD>4*yUJj&LcS5rJX^=lMYfSwb=642UjfHbx5N64Vlq_&)NeAYi-YI_OydEY#Pn!Lr~+"
    b"j^{)>0p%EvJKr&jVJ7TdVn;sllI`KDh74q(@lc7O_WdfIldB`Fvc`688Fxf*KV$?ZFLjnP(t*!A15fNdiumAC4Hu"
    b"P0_V8pP3$EtQ}HDY(DwFXZjfZH1w2M<1Q3uMeVL-26<f!{9Fn{p#=7A6FP2eUO7!@AgC9r4B{gJ)+6M6|}*x$0f6"
    b"5nL#Ujhe)PqnhD}AYr>hNShKrG4<XNN?hVyY(lgU*Xt8?*gD~Bvj&Y$JFbUVIkWM${#0Cb>38S1mOx-5YajMpyj$"
    b"P4)>bZ`86$`U`&E)%yt+PbfYIWkj)4)l|O=4O|Hy_p{Sm{S9$uJue>4Q%_29Zt(XN7)M1T|N?PLwE5Rqcc6Hm>PC"
    b"v!K8msvwyNVW8DtEte2VhwvLM%R0h&6`P_#!<ylSHZ+YC)k%`)H=xav<F<dbBPlTB<eJwp7NgF(RWs8z?1{Dd40z"
    b"bZ53^&DTR)9jsc&2Nv?C$UPjJ{mKsHf?Cfc#s7A-=@fbr=GlCE#mp0RCA!o484XIhl}`?9ihhgn+n=0b<tqqskdR"
    b"g3V6jkxXJ$1UlT(JcD&Hc3~iu?e55yMg*`<w;bkWj``$KnmUqm+)kpWbq5dSlpKOVmXq_oUufxmLzTQ6i^saj#7y"
    b"dldu0SgTBE~^46n`Pj?@@?rzJ8bnL3aFLy}2N2rVrd9Ao|SIJ>`3P#J>I)uvcPgPSxG+~c0O^r4!3PNo|v#<zf8|"
    b"xQ}zVKX`xkWy28&QYhIW3xdBjd9|uW4KQhIr4SsQJ0rxugCx@=e1(fmMc{HECMY2031%$g?v^LH9NrzN>^#+VtUz"
    b"Z8-7{jW9;|inGiU<dHG7FrGQYOucy2txZIyK_*zG4KxlHJ66>5^M|x;C}O><3d)jE8cJGsY%@1h5|J8a2R!>)boO"
    b"YUvY<w<Fx|Bi9<zbm!z;0Xth9t7&@BoFK9`R;M2y;lztAh2@u%t;2=!gLH=$1P57RlR$Ow>(*8ad9k#VsO-s2FHU"
    b"u{=FoFWyQ%~QdKOVRe|p8RNM^G_OC^<h5wJT#U~fK#o%?r*y&iUS%q7(@RbE&*hu1r}zarNmu@X+!vq-xXfWAdqj"
    b"RYQoG%-?HjR3Gh;7WoU88f3sFc>H5z<3=w#zYdyrHV{=_1AA7Gwi=bdp{XOwM-Gx~qIQyF@)<dR0zD_Y8Gw<T2^1"
    b"`^^YX+vQ3u}95wJ3c%8L}>f3BT|669JN)OYyRzD_Sm?oAdI-wQ;OtEeyFG|F!Ub#H<=gTiT@L4ASll{{wNrf}nBU"
    b"3-PDGE=a#5t^"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
