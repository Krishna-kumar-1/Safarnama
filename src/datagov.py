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
    b"kve57CqqiVxqBVrQ^j9yaqJy7z;V70naf`d0kT1X1j73UzbKp2-I3&q&p%2s8POa3PaMAG+AbowbsPR(Q&NHSHcm"
    b"f6N;fcie}O(uzQG{KGwG?CK`Y!(D>IN2-<r5b{@a4Dd8z{ax6++Ig_kIm@UvMmYy+?)WH*wQ1c9sF7Ov=1=1g?-F"
    b"!1nTJf@G*68@JU<|z&u!k|*xMq<gVNkS@7Ze_&8TwpGlc29mR{Q*#Nly0X#d@xX>_lqZwlidRRS5`bbuVVryoGIp"
    b">fHIP>b=q1xif?MJbN8`prn-QyX&5rTCEXCv51^&L`Gr};6;TR=rMyvrYySrVD^^Zs8$hD)cnU=~kXw+jQ{XF|U|"
    b"q1_{Y{llT;0VDy8r?bI4G-&7c36O!YgU~Cua>ycK#nV^jLhRGfVK(<Rn0x93T|QGwI7byrd}uxCp)Kssb-la@=#4"
    b"@7HMB`CQRymBIf)wND!Po@Ab)O9L>N{O!VXyW#(gt?&u>es+R$d+s?(-bWo@#*oCkfMyiWr$i*s3e1Q}ng(xYNpE"
    b"bjZ$_J8$veWC_TF61OC-8ue6tG|%wpWo+Xr#~dxHzX(90b4W6rqm2+Gmu-_qXiw1C?-GHfO&uXF9H%n#9BZ8#MKr"
    b"_IHa9|8wZH?a62fi3EEzFDaOF`DoD#RtiH!tK~xP&SBsdxZFoti}y_-n=3cGXSQE4ab@c&sNR=;}pw(yg}?`cc)G"
    b"obk`ZoHR$)Vq@BD_whSDHMamVy^rwj~7BGaoE22Qhydn5GzaeT%S|r3XKVmH9OjH?f`r3H3|J9+2WR(j;>4pqH{$"
    b"k)QUdXK1@SVZzRqKWV+vY4i9&?Uyok+`e(bjAd+dYuzo{CkbAo<qV46u&9&zq9=-Ok)veBr^vD{xYur9$_D2cV~d"
    b"tOyx9dQz^8p*v_PehXDtl>R-3G1aV(xD(FchM-jtzHu0}tOXZ1>wff*L9jj57Hu6sQ8diN$tD<9%X{0FP8jkS_9x"
    b"{Ial|umxM_v$8wMy(jsykTFxtMOq<9-#<N=?qMnnDxiRLHi%0ebV08M{z;NO`Kn$+yW_zwE>Qs?0RN3{>HU@B9QL"
    b"_PouOcGPOd?X*^9j^u!IEH6SV@|v@W5vs!v_8lPw$!P0JA$8lkFSFg<N|`Ydao|3NoDrrzDA&db+m(=McO8oQokU"
    b"{-#+8xB+h$uf-glu*1N|*3{F^kw3dS0#{D!YNDKt(N`o_Ynh|Z{WcEE)8<wN!{SQMGdfogxwkMbG#P&VzCGB5W5%"
    b"xx<V(wJ%^?SbqHN}7Przall#fZMfX2HG9xRe?m&Dg3%<TpZ?wM7;G6ByNDUscj#oI=gC3IW91Ae}g>mQH4dyRl5%"
    b"aO7`o{j~o5WQ_Ta3^|MDkBHWCaT&lz!|INZ{%0$Z*prHLCIjUIhQ}C;5Xx?hdt4~E+9nKK_xVN}Cy9^s^TX9@I)E"
    b"<{YFg$krRQ|mK?JA*^s<QB{#P&OE%SB)n->R)fteudIxdfj^XWV=SHRd)>%P2)8ZkVUd>)WGrfo?eG=#b#w@dFos"
    b"`pQ!lL*3dln5EaEXgZ_`uC8ImDdw$X<z0Xqdc4wjL`3iZ8Aeun=i-7#&9b9<wDkFlPSNr8m1+XovE*CZh=#Gzj%Z"
    b"MczLli3_dZ?vVi8JCFRh5VK{(L@oqpRqT;z%^);eu_G5f%2LgtQKUoY2E!62N+H!Ze?njBT2c3{lP}t;XklewcJs"
    b"z7wJ7gH2+m1vN1KtEGC9I39^Zjx0_PBXFw0vw-dI`Eu^d-?CpC{Crs{1GWVIZ25iMvoI9b!Stmqg`&u7G>Y`&oh?"
    b"iwLPpXJtV_DVFPEQ^f~1+pT}ZuTtkHaK(B)LQ7SNN#UONce8(*j+M_VQD0p9_a4o>wEzc|*wIbIxMv_>%?p3n(Xq"
    b")y)~Bxi3lhXAn}FWS_MGXnZx4mT1=G?_UBT^G>zFr*Y}o1s^Ij5ohUFIsb3kT#YOw5V0GAt^+2}G&*@<B19FW-f9"
    b"F&+S7gog_1MStMXsLyX8{5&=t0O=I<9`$rmoJ8}9q45;S_N3}(Ls_1orMTF$676MBl|9y`?=lPV(&Zj$b<-v$b#P"
    b"x<+35L=Mbu_Lp@c$IKwI;bW4(G!EUpB;I^nwOA0$zne*BpvOE=BlH^zzQWLKpYUCc7mCsL5D6=S2SZ?Bgwi2}*Tu"
    b"RDFe8ocfZ#2hkYy_cO2z&Mm;h8hOb72;k&HfEu16p1hkUjVGH8o0CsUT$f-thFcr0#}78#j65_pFCV7)PR(QmgxX"
    b"7%9R|PVixH0<V$=Cfo&-%RD&ZsgviG<)c9!bvmlh1#79CLX}=tZ%IMad29vh$$*4#C+7hindxq3KGR~6PI7GW8^f"
    b"x*DPNY3@w~rU#Xvk&VOFB+_k-1xVtD!~09hd--Zu_xF*!6vb=kv*ZU0*4n|bSxp9#^%9?*X;(oPbjco_a(b+d{|w"
    b"G9hRSj4s^!{nH&b_{O@XLjROJZo-H*to@%rE{xJxK6rwD$cawJxdi!FWUSvuddI_%nmiyNDBYrrd9ss1!Nl{T-0e"
    b"JO;2<TkN}SHhv_42R1}6$d`9>tHOpMrHa=>v|GlAM{VyqZY)+WgZ<@tUwr5~|r9+r4D+yt~hp%0~RjkFLnWb9wS>"
    b";eE0ruvCpe_Lgi`fS+yL{t{LkFMqPvlRpXp<d8JanBIfdbX_A`-bN!nYx<fymeBJ`@j_PFdug(%~#V2CLwWsc&it"
    b"{@aYV6!}O*viYBzWCLet$+76D9*ObGiNd+3QW3$>XQR^cKIx7QrsI1l_}$;+#xAk9Rm`l9SP3HxMtIrv8Kv~gH)Z"
    b"1c#AC+9Lo5Bsx_8>(NA1P@=ffR<&UP2=b!QnK!hRyz1=kh3z7=Y_nNboQ%L$1~#uS}Ysqy*&DmZHY=&2v8jNnv-k"
    b"VcE^t*C>RIEle0Mm@lEog+~PiZ=1-E_N^N0M_x2R?-a?=LAvRYANvhJ-^~|avWN^ce9Hc@J<k|iDYJ)IEkiTo;Y{"
    b"OuW9%e#QsUZoB<k~krj@#UaRNrb5$4AOEoqEsg~EJSK=CULL<zSRI_7;^D1djMT@=$Cv^P8netylY_P?UG=^xn-G"
    b"8Cd|8a-y753H1Jm%un>WA(E!(q|0oIP36w?4EwyAR?G-_|E1xZDcjzylYSTiMEcw@GXTM4=V)6JPGi5|`aX$UX&J"
    b"79^vYrMNmNpSah`)@*ztodzdCq`2jCDv<6uidXIQmX7*x8Xa}1<9%#7=K}GY;nE(7ZeEDfDlhi$n5$}TB(~e#Bqw"
    b"hJo%rJ^jDUco*%Rfjb%>=0D4;bPn3LQCnuMpYnM$t+v|ACqo3yT(yWdBNavpvitX0LSWI-39mMy`ll3Phxh|uMa4"
    b"o0fP5g!y^YQ}cWg4Obk;dr&Axm#1NspL0M%)l1Ux<yXZ3FCc8gXHN~%+TS1xDZykG*qV6-}3&itW)!sNp9A$`svA"
    b"0x06P9e5z%+*!89DGEm$9Fc<h$NSYy*j^Oxd0SQH69cmm14Ixvz#JBRZJZp$QSDPwgZs{KHYL%buuOTkG%hQx=27"
    b"(QgR)XnpGfMuAML<Lv+oYp+*K=&c5%s3BeWK&iEsm@QHrK$VLgaDmmR)zcuaV9-5Lv!va}=yLHVm<$qH365jJ*(K"
    b"-bB^0@RWMsa*0Z~ITN&WW5C#mk(8T91LQ?zoG2Y5t$d*UiVdo<$MA^GAT+lk^xh`NdCHp{avFJ3G8cuUY;|_vI;R"
    b"hy%Gfh16xDPdX5J!%<vIU$M^^%mcyVpeHs+^*6~1??g;G|#hfbcvp-=N4>_s_M0Fu$|mcxY?(^A~LJ^-XrQ<}<^n"
    b"jnl&a|XiQMnY@_&>2!T#o7|B1zok7OJS;S6AF-z2}1ejnKl1bhc2{pvpc<TRf&IXFt$TRqmKl<78-sbo^&WWSGQ("
    b"KzQmWkqyyPl$UW7U@&tLrvy!DOAYmXf15*l!z5Gm<hWo=;agduLEQ1!N#h3r#+08%Dd!{~lqgGH_^)H5-2NPBqtM"
    b";!Z)8MXi(vb3Kq;AVXJ8k+f7{NMU(wYUjW+*)M+tNf~y{>E&fMLe0pGoue^5C;#fQcHhk03w?PB)7K!(IOmCX9ux"
    b"6v%A&LJ56HX*oH(X9EZ?0CoQqz!hZ1omRM_ca?q3<U~vc7JOXx#p=lqAt7we!7of8ELw~JZx>Y;4yXDlXyV2~d3;"
    b"n2BDQ6D!KfyS(p!VpurAKL9cSgFVsS)`M7h{@8QBV0katX-yOj-Yq@E<%=0vKq"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
