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
    b"e$DqRr@S_*l{TJjogZY2xiB$FoY*?atP0@I#G&i2m8VAYi21}Ihs;_tHY`x}Od%(0&#lTVpabV7G8*!4i|Zm2ks{"
    b"Uv!3Te^AoZ@-{MQdDOAulZtYU03%&)z+j~WH|p>BI~X5wd2D5y3R7o=Pco{<6UF{`=1<*)x%H#V+eG#m{|mgp68e"
    b"~tFu8(lK#JD<sjaQ!H*k@5Z~crW}1x>)Z_r>a_;15dL7omY|6SCKTXl7<uE9F%q%{3vRWIb81uIIz_HS@D>$^ufX"
    b"Y@rfjD8&tN08DQcoWwdZU%QW-FT~D?Z`L_d&XYI?CU&jbGf!CtAW8|yz%2P)SJ=DqidllED)%6E7MemQ>^wBKR$e"
    b"AYPMo<266=G6=V@IqN=gM3i+XzU6xNzTr^}BPF*f|)LI8RY8Ih8Z*cNu}U^9bkj^30}5<b`V4^78GhNu4EeB4*%q"
    b"?u+(L|Fk@C4>^{7cc(S2%qNY{qWh8ecdcH0{3@p2ES(?UX9r$aQVTm|SqxmFaE$7lA;a{on&qmYfZ~M4rA~qB!-M"
    b"+Q+Se&8LX0Abv^*2fqo>?XG?|}$89iQbOICHJxS$JEcTT)ShQuqHs@B%x1{o~%cJ#_Ld#kRP^UH0(j?+A6hL~8zz"
    b"^Nu3|DiG5m<|z;N5R<?JM!du36tqQ(zbgA<jRuQ-Z`@ck{VcpdrvC}i8lQY?*p2L&AFrQ#g}A^eH3=2a)hPxD9~2"
    b"*+)Go|WZyaGE&Rr@;rBg^iH{$A37cnl$G&Ve=lGBzPiDFrHlq9j&7IqKpL4Hvi02{O&ah_RizUpZ%6`_*t>WDR{M"
    b"2v}3^J3|b*o22ML3j2Z1kB5h2WkP)d9ZJcc0J*o4o=&F45lgzuTn@M4C63LlXs-0|AciE&g^OEgsX6qJ{yoA^Y}!"
    b"ZL1Q8sx)?qPdo(8rA_FgvjJXX@OJ?f^?@A$_h&BFFc2z*m_1VkxsUv^S8+zDb7-Q{qCt7`xY9%2JUn;Z!B9OWD9W"
    b"6<=k`2#(eI70sTejf-O@adldFC;VQ4cnxxGSY5>Vb79ax%{;{1tVl=$xT2v>htJCxAc`Yk+)R=Zy2oYL@dGXJ0}="
    b"pkMX87;V;SHEfiD?uccQnJk(kU72N$E30--5ifK-`r=9BoSv>`5K*jg`djtOWe%XgdQE`z&~J*a;Rzn(M~{dGlf<"
    b"Mzz&{NmH1qJ>)To2^ZW^1`o$jOT1D;SG&8C9ZFo|0z^!dh7_7>+uXnHS96c6p1Oef^OPDdAwPyt5Zc748F6~v{CB"
    b"qdIN4q0qS!fY>7YMgMYai^Uj6PRG6&+pXm1T74Ukl5!DHln=^X}aA^blLzr8+%?@~RC!6Pk1c{F0e<mra<g8NIXT"
    b"faK#XeRa8KUpA*ahpq+5j^5`C`dDxDDuwkmaSSPyA|WIN;>3tG;7??tA8k&Sg$uI4kYmemrl323V@NycAnCYzhj6"
    b"MMRHa`|?r`R<X%@&IA(loJMQkS$-!x&3mO_Jx`XrP_sc1#gt5hSGIotG0kpf;8n>Zc&oC0vST?wPM*HGK?wedKsi"
    b"_r*&4&w5wLZ4!qC+=pbU%339;H=^N>7*tcP+zrP-YC4zQF1l*7QI^iF@B#oLIYy3r9g4b3q+ZbF1s#u+r~BI4A3="
    b"Fd@Fc<))S<Y=gH({n;BdT#<1S|R?JsN;%tG_JMI7l_ETDv1nU_pY@v9dSHnkbYDar4;p{x=&+^>$-OLKaFz$4rpu"
    b"{m@i~fAhkhDMch<TvT-o&H;z?8KR+(7j@=d2U9;5+M-2o|^QtmLiolrwh=E(T!?%5R_YpPc4EIzoCH-f7B7E>&u&"
    b"h->R!i3s;%E0yI*bZ2idHlU`VsZZ1HcloYOF5VK0FmqCr8p%m6n)G?cGZ7&9$dmd|1%(^8259`#H}Cvd0Pe)Q+d@"
    b"ko6a!OBqH_oTwa$!NY1`uC)l^{R4bFalq%Bu&kFtTK$ak-I&y0q?GVJD^UVp;sZ<-W0fFA=d|KsqQ91Db@GIM*2z"
    b"fMaoGG%lIx`|e8H&!yYwe@n2SF2tKpL`1Y{+IC7XhNAoZ-9Fl&mK?VlzI~>Yz8I(zlYPZL1P7zH6{VKTjoG9&aDA"
    b"-H{b$Y>2r3S30BwvYpxtj)a4Y8G-{f!A9v=83b56+&j#(vV*~u;QR>FTKfFgwwj<{O^z}w5uD0dyo5EU*2wW-+Aq"
    b"^U{_EGg;w`?gnCvrNK$2ponT_COghQ^J;3T3A}kKnM?R$?N>nFIzT2dj*q6*`n$Np)QyDXDTIF@aXwHaO^OOwuIa"
    b"^O6JmGOSULnFUVmw6+A2twWd-Zpf>-c?LA*j9|ESaXL}O*j=VLQq3S;rfF~_7ekM$X#eio|53CmyO$=ZqFWH>loZ"
    b"HfsG`g-R!vGMqzD5HJWzW8quZpd^Gxscv@oTqRBg<VZUH%)x`B|Qk7nok)Fuu1JVrFq;2mNBwCs@s7dVwVeS8*=h"
    b"wr6d4{JVxf?T29ot3k0nRym@-DUOW#vieTv~=0{6>GUD4?<SWk*CLCS$=B5bhNzW#DQt{PHZ&JH3RjIbZ$mqgkVt"
    b"g#IzFaK4<m)xrCP(8MQ)>E{F08ua+EI1=>3^T^mi(zbu>sEaLmXwGQ>}8l!740y}=v^XZ5^FW|qG8om@T$B~z=3x"
    b"G#o2L7(g(4bcc`A=Z}(}E5pm*-g4Iv~b|op%2Ta%Y{h*@6IF1c0%JNk;dWH$hO2G5;#gVS#~K5?72JhwgDDXA<hY"
    b"zB)a5kTpP<1b!5=JDGVB&V0s`Yj~tN^o$S-Gl(<Z)DcZ%n#Svq3%O+STYHGO6C=)B{2+fbxAP0|pSPZeS-Ije#KQ"
    b"FM3DU0&VX24y3P?*E50!X+gzKOS?hEw}8Ze#dyh6@<^a)+d;}DLUNR6+wYt}OPVdkVZ?kB*y{um5P`~afmHC4@=?"
    b"&*NDAQbJsgM(unTVh^q$)-h7JpQLseM3vH@C--04v=;xj`n@TNqJAJqQpn8UeaCi<k5n-A~D#-X7(RgU<=u|sg2_"
    b"N9e6G=02{ytS7;wRaJj}Gn}J}dlI+MXxy=un|04;^s4m@H(KEnT3hK!?&&9Tg3Do~;9XuQ}bE@vnLuc$bNy~wiMb"
    b"G;*uH~|{+dxw`y+DiKs<|v!r-wwKuA4lbKbs~j8$-`zb0&UBtfM)yStx;<$)y@qCa9#znsW0TiSOaixdKl^)yX&<"
    b"?%FlLtlk}@>`w_Iq?v4Tm?&{GBLEO-W*&RCQ;=BRr=Ji;f2hL^7U4F<*w!3pR+aG4UL1TvHk)`G7tdZQ)a=E!&D4"
    b"?XrTI0|6rvdTE|394a_-gYiZlm0SwpFcsP8q$mA$%e*N<FjJmG*?YRAo7;1w$4^R2Hg<{FKNOpdG5WL9+u4=mx%3"
    b";t$5G5l0&9|1rcHS&ijVc%;kRoy1AQ5H9OerX^W6o43d+v#GFb@J}m_B7BOAb@g7OqofZGraOC6i!xISP$iA0l~j"
    b"2a^D2e<cJ@H1rHF@%}<-d%BIV3a@ETd9Q%fRA{rS$;QeqU_jPYBpdJ8^>9?;6-i}&J;WsxUanFxBuhPpBul(8c=#"
    b"<OtrRfP}HAv6g0J1?ieXi9H?(@y#<L%eh!(~ttG#DMYvX5S<HBdyOZUr+1N*VhiYYJyGpv#H7t93X6!c$)K#eme&"
    b"+%z^QqUuA#yVsCOUB`VWW7l0%rB|;bz$W)B9+}FyoEBtZhSH=Q$>AKT{6P@W*LHocn>~R+ZhYC`EqWmuV+CMj%J>"
    b"_q4K=WvrZRws%f7`LZ}`$js6(<ca#vx!JiKJGG%MnDc;=i298%l;KO*S8wA-4L%c8fl<i<n-=`G<DmjDzxr6#H6P"
    b"SZHfl2f=63gamam%38=$eidzg4*LokasG8l>!((?0NQIzy_%u=`4p!Ot(jLWywupk!oDmw=U-wh*~;2>Po*?(7p9"
    b"aV7n`gy3a#M&oXnQ6d}28ZHJt<mfoQ}(YE=%_4P0yI&}IDR{Q_?z&x6<fc}$aWiYx=>f-qf+HwaHL_5$A`(s=eR#"
    b"n0Unc;VAxxhaXOK@PLNv%Z)Os|uVk{g9NJczed&0DqPLHn;_ki96PsRE17$t7LB!Wjr`09WjsYCL%k#!odat^D_J"
    b"M0}4?rs<<5)|N#u?SSheMdQaiBb_1hsE-QNKy4X7u@uuvD(%Gu;Gjg#Y_gcO8dBEh_>84h%6~X;*@COipj#h--7_"
    b"vp2{gRQs5?~<1m#BUP6wCrz8r&g&QjN&WBh5+_*$d4^IbA+cRifk"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
