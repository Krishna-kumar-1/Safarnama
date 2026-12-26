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
    b"=!GR|O9NBjAdDbmm+w{g$G1TBP7!Z`oE$#w+e`x$fqtm)7Vkv5<!%dD6@D)Jr#|Gc4q0xM{~P)t4Tsvl3`@}Tt&#"
    b"27#Iiz4hh*5L(EZUUobS?{Ez_x@3*Q?Wq;I@}dX!?srL)EjNXRgF82*j!H#YWW2lSs#jV~<%07lJ-H`l~IQZbtU_"
    b"}?pIUf~`ktcfmk8Z7Dj9qK2mR}`&FY5D~Pl5B;g<03bUY*8H28f~IlJXiAbeJCBhkVPCy(Jw>S3{1FW`Fu^MlJ4t"
    b"_w-s-r0^}idTw$`SL+3b(V^F1G7iY=&#?y$jPX=x0rpGfL`hXo1)b)_J|4&3&pPVHN%NPg8g(Cv#Da(X;U$ch3&8"
    b"5T~&<#VRoimqA&Ki#M%Uta2tHQAu@IN~y;kSN%p;7^RJj67}sFMl6Jy62-MOo_3ejthhUyrU?iO!5F1y;M6I57{o"
    b"WGl>CLmg@?mpD}Ybfv*-A#R4vBzB_#B=l(y#?|NlM&{98F74bgT1d&S3qh!vK^({9%#1m26r2b9AHvXTgWO|?#aI"
    b"$R^-UEW2Y12Beve==AZ8|#cpaaw1{aU^Bs#4NZ2HiLMFYw`3Ii9r2P)xRi?$yjDoT;sX&ggyK6X9^O}rc19KXpI2"
    b"WXE<NC63wjO*-?zzrP$qz;WS_QIkvRil8Gp_x`-;na1|TU;*BzL=tizWB4-i0mDGXIUUZLn=12i-(Y3({fd@C-un"
    b"3$@~*+pF>(;27Re3tcD%NQy=FAQ@#Yefi%w%vWMXc7|%s_!?*k!7>;!-0&?p{QR?PK>Ss1V5t;V}4Z}u#cFTEWbD"
    b"tvlno0*dSl@1Ap>jvf&Civ=kIn^h=C?XF5#^7&RAaO`sV0x<o5;{_$vve5CB9>SJFx81?L&jRprE$(xx5>PL4;N5"
    b"^s<?#$x-A3LH)0ED?mp3#=-mGe-^d<-V11(sa>o-P&u^Ca(8&hU2}4g>DKGVW(^FRqM~`)_8|>nhc#=c1z@VC<cJ"
    b"j&n!<B}3zT820YVBxZEg_=FqLZ>E6**g%yPgmU#(6t7fL_c47Zx5h^@9=m@Br3T`MolDm*&Gt+yuDCp#+Y1GR`;V"
    b"3r;0a5P{KN)Dag!T~DrR9-TG>DiXP{CXe-2_q!l6*W?U38*d{{p>ZrZ@A(jwZ|JMqQ#7T^034WN>%F!(#hbqRYXd"
    b"%K4CQWtLuR_wJOD@Ffje=H$kw4#%WL0lrrZhm6l%dIDD&1F7&rs@y?Wq$5>p-yN5cCjrHFI?+v?#X9#FvL_o*~A6"
    b"KeHNj?T|DZkg{Yb{S@tua5W4h;Mxmrcvv72bMX&fsC1HuVql<TG;LdDmF)jO7O47V}x^FLJ@n-hu&Ca>wSc7!+d&"
    b"ZyU7ov8P&LG#eh;bk9Cnd@|E>$dUQwC~SBTH2lAqqhp(PRLDNRU+j8^(2d7z(#R+nBXTzv@iv@S@R}#6UI^ox%C_"
    b"J3UZ{TIYHrg8FvKE6Gy"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
