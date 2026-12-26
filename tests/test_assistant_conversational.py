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
    b"QZ^G#Jf6-x*s_M!nfuKk(fo-^hSee2>1EyLy%<t*E}!_|2Oc+OwE7A>)oG0oN*2)l<-Xwtg4cPjMu=`S^1+gIvsu"
    b"%+UFz@vjIw-O5~&y7H&$g|*#iVMBCgz5_(z<9)!u@4b{c2tO#0TuQj97VJ0{#Br;3NGBm<Y2K9Zq~3C)h8E}cDAL"
    b"sHFv52l7s(&eHu+{==vh^@KDaGXCx{x%Jz7IIsc$p@_fmjBb(MIU35tKMrZ^WeF%?AKLs0?>|pEpm+u76U6{_;M*"
    b"r6fC>o)1E5WlBp71j}Xu1n5w`4*|@}%iPbIhg@iu$HQ<9m_QLnghN3^sRvtn$ZVk6GXe^3(YFJH*3Ppfc>*(FM{~"
    b"cI{unDAnA1*Wb?dD<g53Fvfr*H-qeyK?Di3Ua#g>&^*nvs~<!z_VxvyPwE{BJS`B@+2y$eoj|$I6h4W4!w>?4l|k"
    b"gg-g<@6hDtqF1n@f&2vZtkZWFRkoiBx({KF;LdlYQ?&TKeC=Sdy)Jbqb@$Dm=T-+i1hLM$n@mSS)f6dOo4d6&Yv`"
    b"CSUD4^zo^!lcVcvpc{ottV%W8Z?V5rQ}1*^v@b>JzTHuyTX9Y=4-!4zf7yOZcdiAEsO_8oqbl(IBoyN}d3m<qS2H"
    b"SF4;;3?7HtNaBIG3klGy>jBaR*kywfVY>PjD@?iT<CN)T!pX27IY!9N$R1j_`Ww98Tb|zA=S$msUc^<OmvPwY6dq"
    b"MLcca%>_*+Cw{}&;D)Q9g(P@7~eV`qsxp&)<`i7;UKu1RSVG^F|mTG?aIsMY5D5yDX8QkY9T#rWAeE++4woJXk_C"
    b"QH77rS^}x3yH7!*^|aa7-TTq?8cBEukrrB6pquFSXY-hX-zBcrSq1pCYoy?FJm_jtpCW!^L}{A=&=puU!0MUDFoB"
    b"5;%&&9t<~@dqW=xB}d9G9tpkl?x?pcK9uGTw3|<^I`S#j+;T3^E$a$OlHYz!%G<dvBJNaNf^oCMu~KvTPfA@24!P"
    b"UCLkoOOG8kOI4*!B!x%)YLXs!T*IV-L<Mm+YJFHeReGd%GGR*Co>{s7fYlpVpg)z#3+^{xlSd2Z&e)6_`pD0=~%("
    b"nXZAu<Q`!(?p3BZXjKe%O%m8?EptL+>-#-J}DG8ZaVaUf?t3w<{Lu`rU^v<bof)334I7Gc>BnItI>P-kxxqs>#u3"
    b"T-}d7>nO?`(qwJDI5dGkna{}gY!JG(P$D8Z;R{p#UR96=qc~q2Rdd25<GLWfmG|i3>W1kD3Q!_fYa|%A2eTew|3("
    b"RW|dOgs{Qs_hy2Tyn%?J0?lx%dZA?Yf)5Fqq>m(Nk{VbG3K!&z0|XO+UIr0JTrMLa}1Xm37IYYzE_I8+r0K!}-#_"
    b"T+Z_{_4EgiGD34;hYdy*7K8(*m5}VF2;oS|)otzh=}`-4QOK8%+(cQCkd&v^a~zmy)B4xm1PO*(@7FQ5zvdL;0?y"
    b"3L%QLqSazN*4en#~wEO^1VP1h@2WKt4w9oDB~W!%aJkq}XTG)ILHH9mi0-xQ5zhSIkmw69`aCz&hkUk>(gKu|??%"
    b"#9e-5j07_G4`3d7^!2A?(|8GbmY$?b}S4Wl!(@J`{Jor2NiRE{Wqna@cgdd7qbesRz?eEzLI<zr$8YD+C1(vv@4~"
    b"|Gw7nS@-oD`MnWN&F-UABD3sh$ixQuOOKuAe=3;b>sy|J?ZStmNAqFy4-q`1+8l%AqetW+N885O+l^@(p9IVL-kA"
    b"wd3gO|b6;`<y$Fj{HzGaW$SW?Nm#B31%doU{1Ix93g@!ae`z=V?qV0d<V>^s3(_ZNQ)uIyyRnGUx9Btkhnr5<P63"
    b"`dMFn%z=TH1^azz)M{N}Y6W^x_YSsh=do%>A8UwL?vhtXUq^JosxC-azh|jroX5rR2sq?dhy2wq<@xgn#Y_IScQ@"
    b"nPbgaBAfbP#dxOt)#mw$8B0W~ySIP2P1|018p7rFcJiVAW7S0@{uo>9d49~w4<ejmBJxN_nSi0n{-Y-zKukkHAFE"
    b"RWZI!EL*VT^C5zBo!c}s<xx(J?0Pf%>xI|^35Q`sTy`cNP-iC!XS;Ow)ou@=ohP}+|-CriM8yfcTIuEHtKj-x*i0"
    b"D3JfjSKdoiwlu{Tf@xL*obF@WSYT2Xe!#U)1ZUk+bZi@k#N$ZF_jc_{&43lxnY2{=*sP`kx0B>i6zXk5e-{XNc9Y"
    b"osQNbPS^|0U!NX~XzUW}$(ieg{$"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
