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
    b"t}1b3NUo2$!%`Xx-Dh65eh!C%;X3npA|muQUku*dI$vHbXg%lB{gLJtQ|YbieX%6)c8lIH<~e!>wbu&Fo^X8@EDf"
    b"4&jnM5XbbX{4ogSzcfXU#@!~U{yJZv+X{W!MC`Gap{0Ybu3yf!OwA=<RQ?a$edVwGJgiDYDpQ6Z`c^8Z}hV)J@X_"
    b"={o+9&;-m_>lp*HOkFe!Gl$5Xj4$$l9c}eH&=nt&b~<sEjHZiX(DtHJ*5%riFma)mn>DYA=U=|QfOT}68V}#ts@O"
    b"v2U0LRwZ9bIlpKRWF@5C#fc#;Nsc7iha<XnDMd=+tw2zM=F|JT-<O*A=8_FOonrDpKVqvl;l0AgF=-D_IuINOrC)"
    b"X9}D^-Mg2@uazsl^(?JxQA)L=!<5x0N+jCj13gNh+nkk$d=+DD(uA5X>I3P`RHM)1A>28JtfoqAB@eheGCFPdr2;"
    b"H@x_PW4o*y9KIAc1rEwB7X%R7R1UTXGd4HhXR-z{oWNnz_P6c~^9hyoG(YEy;*Hm06B7W+L0_Nf{Q#T4*M|^v=wI"
    b"OQ+%NJ&9tUlUo+t~D3$gJ2;iWHx83b6eJ0(D0)(72IXjI;SeA?-<;%jgmJBe+to@#vJ<E%S)&#||{t?c<YOc4@(<"
    b"x0C|Cy<!C?sT4Sk&bu|7Lwc$tl0tyV$J`6Ps`tGU_x}%3FJ@AN03JOJAiB12c&Ov=#iZCl;#MJaRqR31x88cjXVX"
    b"uXY#E_^7sB`G2QF+eHK4}j#RsVvxMO3nZ<pZYg={bkfoWktJ+wF@1qVgm{YHfHlM%D$nR!~*p~GVYxat8T<{ji8y"
    b"z<vD$eVa*Vt-sWr8KZu|=mroE9aFGHwKt-a-?$QB5eJz3dmR@U~lzHH!7y9Uk8=|65k?s>=WnSjEgOA6Ci&bFpWL"
    b"YTzDo5JO~r`T4rdPfA6b16)PBzh&`Ck9#vbL4enRqFc5apd8&L{+FBh6v$rOlNfPl1m1&}b!q4iFd5t#rNni$SU="
    b"muyh+KA8EL4Sng=@he^`Nm!;IkSwk%@$_cO9gSp<ZE$#kU(s%EH9uV=u+Ydb+^fK2#rkbDKNH?dlmU|9QElgPz}p"
    b"2Kvcue2lh_;VL-%4~aP3#@?y?nX~g+i{PgpWI`KlF<|Ju9UQL5iFu}(l1kG=3$5=Q+oNm{11W?%t#9gC(|(+#}Oe"
    b"uFYku*oq_;`#djz4ccMd65K&VjJe^ZVC!m|9e+C%n+ACaFPz2#}!q)W<H+4cG`kHz@0B-sXa+XW*_9g1?&$x)KN^"
    b"EjQ)8;Vc{0Ev8U9Q{Z|H31+&axwMR8Md{DQ`c+O$MdvPK|Y0-yBjSR~ip>Z#g$6-zYR+h4wHjmB^8hnQ@*Z>v`V{"
    b"k@bQ)2UsXd%Ord3<^44+`>{7pf1bHSd1^*m^4BA3@yH2a?-XH%)+ne|mKkGQ|D3QmonX}Mu}GB6m9=bG%&Z1OgUp"
    b"pNcNdPQ9!H31&kebvd}IC`Tm{l{$zm=vie6B9*4;~HDk&}?LOU^_&7i9^Yf-A@Cs(yOY*;afY_XXv_2LroQ8tGQ8"
    b"Xn<5T=+&;vik&cXgN;-lY~zE1;l&@A}I1hV@qW;23^<bWr$RLeTP(@xhy|7MA0aRgA_nrnqfs0GCik+rw<CL4%b<"
    b"C%`F~dz0jq-YQ82=*@evWsj9cqi%uioJ<h!Ew_y_UL{&-e8iGXl!c^Fzcxd<!5fgx4Pt*=@Ng5=@u4<0|&wOlefb"
    b"Y+@DjlZf>Tp;6)^NOg?R-Z7dwi>e=|w5lge{Lj!`eheU-}N3aIur&G!VsZa#v0T#n*~Y*tiJ`|3zKf)e|Fiul@l%"
    b"XtrSqKT&lPuoVnTs|jOS0_-5D7L>*)s@mqNsK!984XU11(|N3EY=If*<kryhG%-|9#EKNL;s8j%Izd_F%?uDe12^"
    b"F1Z2JmZcY4Vn-MB4#-KSMg{Ax4Yk|XJe9Jt8l!C1R~-vJtG<A)2v+CXz$n7|cZc@+AW!9BuU5l3fIvDAhe-F-Kps"
    b"_WFERyC>M8r|C?E}c^&eU}5lvZKrD;XSahrQq|{a9lwTchl+Q!eGpir7`R4fbk+qYZ0-sCQXmPLQTT=pup%^q<?-"
    b"#I-CQYojaNhuR)!iGk@OvKP3O107p4ts7p4`P)fP}!deb<zxl;S<1(xxAHm>+Rf$or&X!Z<>F!^`f74EZ*0!S9GF"
    b"u;cnw9v>|5W!|N)reqPhQBnau{ChBY9$F3Z8-l1D==2`uKmuI-;CK22~wiVfTT#Dw4SGb3!M}TYl6a1%rChk$MG}"
    b"-hnR9#j7869zd+<FshWImm}VDc;M<_nur{cW_{m(P$O8^mw8@}xec`g<Q0MP<pz<%lzvEF1s)Nd0&<T1H%xkM7{p"
    b"tSHB}l67QTYOu2fKO?{i2$o^T5stEFRH-QTt*Lv7G`BOKUj&7ql0V$UM4SR3Vbj2!6z*4QHmv$@`GD8ovnF$N_S+"
    b"12?t8I8+MgAF0oqz|vn<pPP?Jx@_V#Qk5JH>PXT)m-fNN9IE4AsWEc>xKyKeh1h@cT}3f9T<;at;w)_QOX)(4{_I"
    b"x@$e+MUJBQE3G`1{gx3LiJ+1I`>>LkSIV=;aBUr1W_e9Xl=x-{|0T_0<1T)Qk&$$crqm0*=`wI_9j|)y=y4erb?N"
    b"Hm0+3@=9kBu~HfyipaBbLCZ7t|6;uU1CN&IrYoQT37Do;aOt2&pw#kYOon^Kb)8>xnoYPlh;>=bqxv7j58K++E$V"
    b"OfJ5ySmyr?B+7+#OO1HP{SpC%D5%3Kam)UQS;~3}ti-R}Xf5W3-R`2We$nQ?VN4hi+Rc*6=?PWJ2td{DVc#dp^;j"
    b"KmJ~?p*>x?HI4>n_j2f|pTxT@4>0q^F={OjlNu;C!9ENbMwDl$GID0J+=8{4eT4`U}>8`46Y>Q=?M=Abhsf|e5rC"
    b"lyX|EcV)~tYcIG)LAw`M8V}ut1r~<4Q@Q}b7^crmhY8H&G*y(6Nd=tofa8>McN%5zjdKWF;&+~CFF(&5deM^sg1J"
    b"Zw;mtz&Z7M+kMtyADhTfXpALw`jR@OFZoICcf7`nqxZo}@Sk`ZY46^<{WPU&>Zl)>xzV5xWqK2j=e}5%03yP{BnR"
    b"Z+xEafA%5{M`O0m2;@QHSgo1j!+QJlsAMxqXNuNR2TBZsyZI&IQXp$?drBSM)>)1T?-ci-Y%46-ll^0cpD^A)mG_"
    b"gQbB*APG?nKLENJdEkbkkLGvlx>IH%?{J9}R3L^0r0|V%pBpBz4*!hb+LUiR`ns<V?*EzUbKqI@FNyh?cXT9M6u("
    b">$uol7wq`i-qul8q#ReH7pJ*ImS8lU-)DRTL`!|a3#EwGWOmR1z$^r}A2wN6r{Qv=CBRLd5rg1Cx40ko_sYiw=MO"
    b"wnD&7fyV>&WifDqhb#4%Z^2d??x1nQ4%Z@E@$18v%~Cz9dv<30%-95j+MR7{C&kGHJ&zeG#THfZfHF;DAn1h5o{~"
    b"#<GlF6tqHO;mIL40fH5b*1<pp^v~{$xdotbupzb<0*Ck_~u#wUK`Y_t|`yb{Q6T9_0H*@!bw1N!FvRnLE;8NRSQ~"
    b"P$|1Z@pJkRCUc@IJl_lNgg%jpBa=rbEN|y3R*Gw;lemd7Id5y<?SK!$xqx8c59b$ye|(=lYec{AJe&jh;(esrpH>"
    b"Q%SNIMxF7`89oU_o}tj*h^I8=*$Jp~n?Tyzbu&Zs11{PrYwz|)7hl#Lu9#J9e>x&=&ZI8KVNDnB_=`*+9j%HD<c2"
    b"bnGC<CW_Q{2^d%Gmp(mr9?j>{omVUL$Wjg;#o5RH|7y%xRda;JQvmx`Klc;oHtK47$Da1mAr$197uryIBrcs1lW1"
    b"AE${KxhqcHvOn~Zf2=BNEz`Mw5r(+j0-Euai)5CF(}+Jq+5GnmI$NNLvu;hK(PlNgjl7S<))`DOt6r@E3&vBC9CR"
    b"Ld=J`HOGCgM-hB#yPwSAxYaLXnyhlOZb~t%&3q5Jun6ftr!L#QX&Yj4+wQWAGcR=5uXg#x@zTAqDJRAYc&JSV#SC"
    b"0YX_v1Yu+X+AQXXKE?8Iut1?HE51%de|0)x>n$)n~=xF2gz<p|&)GmU~JPGq%}3b~Ec>KT$O3ntjM`k4!GULrp7L"
    b"FX!kR>FNZ0VmJhqPe3{P@iJf#q!m>TT)z$nE-)Gih9Hkx>TTp*V3N9jVv$kr?mvy^AO1fd#yR9hXBGZOKH1LJUPi"
    b"DQH`+cqW@36qQ^`>-axLz}!wlAih+tM?HPbDQ`jmf8Xh5==O*4~1h?crwDHWVt&HFdu+*Bl8JVdG}nXk6{aW6YY$"
    b"t^eAuHyDXfbg-fq=)D#`wq28honX*+#lyR#E4ZA#If)R3ylF~g!^OZ9-1TkQ*rnYLlH?v2c8LavsC0gdz=ZCQ6^E"
    b"uoH6TdT<v?J2`c72n>c6wpsv+kQyGFAf8=R(D4uFmy_WK#WI@=LMXL%^zLHHx8bPwmCz(~H_@D-m{idny6oI7dW}"
    b"7&;-qrcrsZ?o-h9p0a9n3V)<lL{_5=iBQn#mYo@yFFt{kcJ7N5LfCWn;xu<({zBkN9+@+$h^T<PXP8Y`QTjd)pz>"
    b"g1_8)lnq*RCRyz1z>@gymdl}rg2B~MnJEq4|HTiS2`*=Yuq0Rs6hDR<ZxC+=@rJ%b>Z-!c>=dnJV18<ae+lv*Jv8"
    b"gU+-B8c=YXghDOCHRBdhvPFjB+Ua@8EKUpZbAA+m%rvw0NhgZZs#6{Slg^=3$CfGF&|Wtkblx%p+Z0_TY7NfKWoE"
    b"(ZTA`M0l)*LeyLJFSUQ@TL4wnes4F{iVEC0yfeX+ztUW+6bO{D>Fmlf6<yyXI`<%=w^^Te*Qs%5klx|{4uY@0yWp"
    b"E1PMsiP!L_OSVXmCd<k2O!C!Pj5}JkZc4<1V!vOy$B9kXbtXSt6PAT&yga~Vym)n3y0ksTyaa^;|r!((}xGU;~hn"
    b")WPn68w=IVwPc-!5#0?w=izZkZk4H3j>pWNwFRp!a0#C`uQC)cd~|p;Jj)@B{TJG_i+@<MsRGut_JA@Fa;#NmL5B"
    b"35etrw|S`?WwUkH1H7Eqlo&u1?7iX3G}Zo_3@Y9G5I98p^{6t^6<cS`Vk6rbn?yR_KE!D4MBuA^8fI|<FUcO}<kF"
    b"djfzbPuRN=p4IkW483*GyuB{TO=X-b`}i&`U*eArH5QDJpR#GmM{)_4Z?pqPXm&JlCR(DOn3I{JGf0+Z6Po4l9$+"
    b"0qT?Mo{{MA{~cFG?`1t!gATeHg3jcIHJo4m(j#_Bx$)p<Drp%@eWbvQdW(u^44k}FRviJD4ojf7{`6j$I(Ks?!gZ"
    b"jdctS<MZF28Y6+h"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
