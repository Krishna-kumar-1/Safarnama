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
    b"n*%fGp<FYa=~gd-qp?(*&-zKkT>rnGdn5Ny^^6YOTNK%AH+6jccj9+V`X5T>=g3FV&os|qD+P2?6@Z!E;>xI8Zl<"
    b"tSmNOT2D6ZY-Y5wLU(^p`MP1$O#W`UrUo+$$%om<@MvTBcBU<@Oixd0@gpY$AX6FC@UaDAQxX@uVXoS#xJ2f@MlZ"
    b"=twj$0CjMG`<m_vIG!OaIn65o7AHcfY1SJ-w>KVYm{9P(E14bFFLcfJH|niSBD^1=}IY*d?zbPg|l{qpKY6`j-LO"
    b"??SLH-&_v)2dJZT1eO=Lq0OE77S$y8|olU={&UGhI+SE-#yk1oj4X8=v(4dFILe!ukpMjEx;I1ofJkbo!0@#I?W6"
    b"_dKMdHc_KW;3n5VP^Ct>+q>+%1x>?J*W3MzpLIX~<QqF5?TfCE26nIOy(=T68}f7erXoNz3E{9ank6bD>$O)r-9Z"
    b"UxKCY@AuY(AJ@4`@~=i5EyIQgGVOqM{*p)yfzPX6eLIsh{)lT#`C_=Pl*wc)f4O0t2Qe<}G@j2yOQJ)zXenmih=u"
    b"T2pn{RDE%wZOS8YvGjbv3eR=FzLzo}rCZ)u}~x27}s!64A-;{#k$A_qsOObe*10FpuFstZ0>qM;ZQ(Bay7p)bG=r"
    b"nX*;cMtini6joZmyvh90EjxZq;=sLxtsy+5*`=c2S{s#(7(XeH8S%XrTw<6U+Kj2H<I=kZnc-dEk@{NKMl)~iuz?"
    b"xzAN_bDaZOj<US6gQny>|;-|XSVg0%@hMmiuV31Kj)~orI?GUPI_`|D?|C(MthHCi9@^<xHx}K#$qU@1n{(~gXOm"
    b"|$Lf>4HnrP~~LO7>#`@)L?S2szJ0<>e?B^h`K`q)icCWQ7m<yIEe%k_h!1DFF|vU-LyNZ_T4)^z$^cR$@g-Uw&k;"
    b"JCLty`MCXUN~D}YeZDN#eB0+B!t$Xm&!~KyG-M*kz=&O3Bsk>9pbi87cQP#b+H4PAG-pt!Q0+5)B8l^l=$A8A02n"
    b"O=p2Hge7Ftt1Nxne5tT!A9!5a!(ZiEIBuY_Iu*`3F~kpa_miBsC3_Jfe2CfEnjps_Y)7gY~hPX0yhI{ejaeU?g_D"
    b"F&ik4XPJ@c`d^CNJxBha%RZBFhz)fxFwmuX&I<kYMBFmFYGuJI>H8dkzt#uEWEEr8b_7?^q)jUVk3_zh+`==<Bm8"
    b"q)dn*SBc*%^cJeqZQ0fr>{JmmQH%NNog_FdDlr$-qAJk{y&sS?eqSko@K$_pbAKa%GKD`j*XZ)_c=Z_lwuta%qsK"
    b"Kr>pG%W8afGW<F6gcvv?mzqt8{TcNPPs2TPZdew%z8m4tk{2Jb3*~x1-y>u+uNEhOCO@EP)WUP|R2010%X)cK+cN"
    b"(bJu9r4d_tb{gm*VXJq-ggOGyw_h)%Dzugxd*k_RAR*FLhGe+1^AkIgsrSs41up-h<<>>>v)<^Z0<r&PFDTBTP<B"
    b"&d57Z0q_f$-Npi)5pn3oH|SOwNLcf%Y*6fS(GYCs^@XqDcR-OXQ_Sk@-x$&5{PNc;abm>>;>@cqYbB|^w15gMz8W"
    b"gTI8l+!=@YmkJ-{UdPKdaw2aXRgrAzXOM-xH9Vo*guN4nz!X)GrR>=IP;am9HA`JV8Aauhk?1<D8?3cyy{xNnY+x"
    b"?<TRZl+6{(F=d|~tPW)IA29}-qPicWfTU=UoeRlAuj{onM>0lr+qM-|f^=>n69Z&OCzvz($JFP|o3#^6o<80Fu@;"
    b"PU@iFJSSMq0Fc(cE0>{I-W<G7b~_xTfr1UB%)(q^3HLo`od+-^81Ifo3B5e=eo9ekH7GacydTMw!Y4$e2CA28HyL"
    b"6X!u2_Mk8{uxc{j)mH<Yo9>orQ->fE$%}_~ziv-}%CH1dCO)kNkKBaBNR;Z-?b)x^L4M@jw1=XyD`hvJFB<&<#4)"
    b"$sp`^jokw~@{_NbLe18pf5C;mOVHxe^*W>+FQR=E2zq8lFEuA<MzJG{3vAfw{=1@nJ*zt6;371z$#wKw-)S#FP8j"
    b"4Sxsv)|VA;Y3~T+laYG3|*r93Uzd+Guo$=)KZ!S<r;t##4Atz0i+h=1i9!B_v<*>7G&%u^Q|$%MY1C<To>9@Bbv6"
    b"~u90qubQOQhsf`Nfo^Q=pSoyHU1{z;LkjOBpv_M+cq3g(Kp#_nK;K1zwWqtmmVP-W+f}9xT9HNrMA55KZ<b|&oR%"
    b"S9_)OKJ%9~eIF86)A?+frsQ{&*O&RWb;L%{D<Kj&>@D&MsZ5Vph(wJ8?OjUSL7@Z=&Fx#^7{)k%5Nr5GS<r3A#us"
    b"T_F+o|7`{=THc;C0CXH?AqMrF^6h=NKJu98vgb72eS(1CVJzz$hmqWVTldJwl6vYa?`?y8&rzf-N6YZ1nT1=@^Xx"
    b"N9T)Bi*plI+{wz)^Wdnz`!BusBkBt?gVXM<b(Po1sjRhmly=y|G<m$IN^R&6Ji>AaIH!zHQ*R%q$-BdI!ho#Ku@<"
    b"6#)3!o&i9pgDJILq(fSvFa+G<d-n!OOB|!R-*vWOe#z@_Z0>nwmG3^xf=sf0&OMY!V|9<h_qLX|E1EcYOU8!g^>6"
    b"9pq3yKNI|_`f(;@E9s1yk!l3mUw6HZwk)ct)N#_un*Z<u-_bq6sITiKl;!T2lgEDR}gtg6g`CS!(j7L3!Lfh09Vl"
    b"6f?X`8{Zan_RcS{P_#S&Sg0YRXDKW6-f%+mvfn;8SnK>)Y0hMwB({WC`#fk2GBeOyU&5t4`_@dHoWsH1GR&g^K5u"
    b"YzmX;NJKPwqWzXozG#*;4!8^MhQPFcq$pD3eXCvPckxY+Zx)~IK8$%514gq}aAO9%hE9$nc#WQKrvx+DN#AOJ6Oz"
    b"!v>FhXzT$*B!QUf0-1%H-(IC*ABVL1(d1@8U4CBeKmJ(Eq5<!mG^hx;Te&Afzk$sItiPCc9ddSy$bl}YKD^?dE9o"
    b"8oggGrkG(eXJs0;YQ<7hxi~Avdd%N`ln-;F?u(7E?Wk<(oLtB?mtGK807T_bM;;AOC;1~U_$9~5+!!bMWRRuNaaB"
    b"ijIS6-eQ$3wv1><VnFjqdMfUrT+#8G>LWJ7gWnDI^;U|<Fg-|1oWp(xw##{F$r1%R+3!ZJgrjjKD_{Px{Ch!Gli8"
    b"h1NBJWg`s9xpcQYEt3Tgo~^r`ZSdlq1UERO>rk74bHvmw#dpWn=vBEN~K;RX?}2X$&<RsN;wSaTCBkLV&<lCty25"
    b"kPz;iQ5g@)A`gRTt+g6LG#iC9B@YFG7uJLeuIdH*Q*(G(Gkw1+ZzkPeM?_j&6gH=Kw3iE|0g-AiPgdGCh4r#hek~"
    b"1M#!h7m(``{ghhq`xxxAIO2binO%FLDm_YN{te;J|+R?yo&u+og@_N88DqwbcFh6-huOb?x{#h{DwW%@bK%w^Oe!"
    b"SX(UCyQBg+jpZIJUNxgKW_d-oHOPj#E$FYm21k`D?f<7tAc6Tr#sAi"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
