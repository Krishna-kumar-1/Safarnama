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
    b"=6I1o7E-!$+K@p9*Kufo+a2+sDU0yWVNjv_Yyw5$#CIy75-qHSI6g6R#XYEc91m)P{UNdm)$eI`GkPX^hKqUr*1;"
    b"2&MyNs$p}bJAuvYW)OGhbmJju?3xrie+C_)L!vbYJ{u!20}m;u)ZAEo;hoR3DOk}G(>6!R>7Qu}Qn<Fzm5;6S(_)"
    b"?!Re6Rt0zU750~k$XO3poKD$_ZVbvlGL+DG0R5;B_<!|g^*d@2QhdKqSFm{=}wd;JpA&mzFi6keQ-xsgl6}%!ymO"
    b"zkMnH6x3#m(Lt`=`qDiw4oHC0RWA1!rSe5@!w|i|+>Lnmp$2AT!x`PO`E<cyFWF9R_t4eyz-dBs+-M^`I7hP<xG="
    b"Nty`EfeSO5t6%KdgDo$P@0~UgKtC4%cx!QM%Ct&4ItHVBUrwvg%<|YsJn=vztPpN*uL^JJ(Mx?;;7Ktr$XK#>aBK"
    b"yuguu@aOYr!<O-HThS(I;2^1u+=<%&gtR~c@M8u?R=|vqJ&NfvCW_;qHLgzgKA;#HC4}gFS(~HWsq0EJ)+ssYJVb"
    b"8`YA?e4KBLSxt!%s<<4Fq!j?V_1e&gQGE8$oQmmop*cvn7Fk|=WKIRp+AStF6z<_etmC2cwllcqdUF?NXtnyK5Ja"
    b"b{Wt$hTljN`Z{~FDPfI72ZLgY00ci*W}*Wr9R-U&jbk~rWYrXYR3xC&OLbYtMg9EIT$vMs{ca1HgfK>Wu~R-pLf$"
    b"vsw80pv7GwRS8CNBTmV}C>(a&w%3#_ps~bY*Bh-ght=WT(Ex-quM~Kdn?C*(7r1SqSK5=zNUt2fvCs^QepI>25(a"
    b"MLvD=Ti!WamJC^ts!QXOlRhFq4gAhq~#^-f>Wuh!TCm+8pv@ZtD+nOXI>z`UpQ&Vo4SOQIb(4p#RXq1y7w>ka|+%"
    b"7<L(!YfI@5PW^bTj?PDjlx@CRW$l1{Sm@9*d;yO^i86UzoI-Op(b?aH;2qgYkP*21y%Hh4|L6Qb6vMWNfkN-(Fi<"
    b"fQoE#q>3ENiu45*s2Pk$U-<L}^F)aC%V&=$uJsfRuq*zGkt^W@vh?^09#!b>R4#QA(trz0kHJ*21J`4a87hzKg}$"
    b"r|sKo@zOdK}O8=<j`0R3l8m5+y-L&uL~rf1-;#*9=#T^>?;Z*bzS)ygfM&!*8oIxx{${x1JfyesWUX3hrV7&bxe$"
    b"XI!7kE9Z#2J&jrXoF2CEl(3-`Mpi#}`UBP`!`NgK(GXFnnShn?fs*}a5t{~Sw8~!2aom*k};sMVT@Vy{9K)1Uf3<"
    b"oa%-_71aFT=?AE3bV{FRJhaJs3w`D23yKR;CMONgu!%ceLp>uZ4&M-!t&S*q9>mIkz5Y+D%WBUKwY^Z8$)X$39pi"
    b"1QWg);yxHGjTTcBA*jgk)`QPX{W#%3p}z-V0X|nJZeb_msd<kaExt}fe_q1ZIkrkWL6%E2VAoC=1$^+j?o2K$hw<"
    b"e;a}lIIB5*Uxv8exnk6bQn#aCDUG)D|5?TWkrFllj5u9hoG5{xxtxi)S_=tL?G)l!SNc49fep;Sw<gV({qaT{S3B"
    b"_Su|@#ebJ`Hzkx=z{^0w){FI_McK775rE574+M1CQ$f!Wf{%vR1*cX_ZEj!JpUpIovXFgAN|vUA|4(Lkl3NY$kqw"
    b"Eai5sbRR5gKs~?R?|54+&TzWI%&nKq2Y<NiZo<K4fpuH5ndKpnkh6O3QQt?bTI*1qgt1Hg4EA!z2Y8+CCke|~?JL"
    b"DI$_)r<7iq-Iore&)q3j9yaUhT{xAH0<pc|`tE>W-4QoECS#-Fdo)$)QuVqD_e>$BF8JFsixcO7F8aeIE(D-;nnS"
    b"N%M}~-$m5eg06ixzN<0VpfS5L`C)1rOB9+ywfx?DKKOuSbc`&x4~ieDSdZ(6I*9f(PNb6FHIBEl!-gwhjNw9p?HQ"
    b"M=Kk_kf7rX;~7cbZMVQc&F>Z>j@pPjq+1u7x|i1EqrNBzy!>52eAl3MqLMq|bw^f26{E(Z0hU&H073S}Dmd0fa&u"
    b"3QQDFg=^W;<0)%Is^ijehEX-_pQ>8s96Ji<mDvgz=(CREg2{h>1r#LejNav)XDJmiH6DBd!zP#54O_y%pihPuN62"
    b"b)>ioDQ<FW=wF^Ioq{R(at&QRV6q9Q*NPzsSP0qXoH9$kn+9orNSWowmaimZ@R2m7$r@)39u4mB%62k1X)gD1|tf"
    b"N9UX=2u(fTe;qVpRIda45CLS<V-T82fj`j@o^EhK+?5Wi*%Q@Biu6IDtqYuEry~K>2!+4Iv_QwI9nVp9Gp4Dur@<"
    b"eVZ^aw{>Ngqy}!^EvK_$)}70z0iNj)p-0_vwPBz&7ci>lQZ;#LUY{J>%`e-afefe*u-2%_GEnjcEVxspw_h7(Fw1"
    b"EEe+PUfCLK)tw>Qlqw9u+7!)N)!%JMQpQEUMYQ2N>TcWL<c94pf1BS$$l_H<kxB8n^FK_$K9lZ;jVur&zVtSnpY("
    b"}96aRh1DjyN3dKP$I)Wz#9}`en@?Ea#LvWQ3oOV;|#E6G=q|FYv$vyi2D@pB7D;1{^qU7BnEESm-U1|`$RqgWsa0"
    b"yn0dBVp<ySUkS+`vJERFwd4+7NLk{N0<DdTs$@1R8dA#V$kAu=|I7gEZLK}q5Dp0i^(9D-y8mdoCBgPSk{VT<T6L"
    b"Q7dIF+YYpr{2(!z*@+C|9trHcnhqu<)Pg7U~u7@5#yvHc}T3=`R+b-MRB?oA`z2=szt~CA9*-8cO!5YaI3efG6v}"
    b"+HW+p_ysb!+8WQYk2+0Xq?zv-0DapNAJcNXp17V!d4s|+7-es}kK=A~PDh#0%X^d~Rre^x5q-_fJN09*^`E@iQ<U"
    b"4jFhU0++Svrv)dLd+_G*FeGoY|4nm-_m)%b!Q9l2z{V=w0@j9aO7eyKV4`d$3|scwK&sKNr-?l6vr?lZrHJyqJZ_"
    b"jr@vLOK3xK>8&tK8z%DwwMAstVThO$RWJE^*8=;zaNB&%=}#v){%O4hy)REroXi0SqQRY{OFSH2b;?=6$xqnn_a="
    b"3Z=F?;K&v7%fu7zs>@aOcN1%?4vVvkKpg;^TDK~TUO6Q8r$!&SilTk*yoM#-PQ|tmPv9g(S-s}{Fy)vV;gaF;D0t"
    b"}yP1q3~_Hyf;n4y1h>IgT5dyy%;Zr;;Y>{H{y^WGo3CK?^FtFru}@(M1Q<0PQT1ehz|mud$K=JBkX74`3B~HV$B1"
    b"0TBK?x6_@R_SZ?`2cU(6DY?!;F>{|*m<UfK#EegY)i_WhC<easuCw0BGvnk9hOgUKVzaWa`>#hs-*)I%YW!PXge#"
    b"Guc_(J~c~52RJE?8VnK}Z_#X&wVRHo~q9tp15tTjca6P&h~#p?|64Mk|4j59$fr;V&D7L?{RT@w8A)Hn$-^hlpCx"
    b"8;w(SO8f+>Q{_>VqW?y*^WXeMcW~dr4jYC3CX|I5pcW=0P=x@SQ#O{`+Yn__e*kO`7h4ibf-y0t_U}t>3-vqe7X0"
    b"?BO;QZsVt!ecn&evV383gY3@?S@6a4jaF%Lin#x-"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
