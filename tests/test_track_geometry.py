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
    b"SR}l>n>21{ca=|EnnS>WS!0hY<kSHAZb9c55sZga4)&jL&R{9npN@}8z6xy1s{>7aM1#T`=9Z!~h^_>0DTHkvYNO"
    b"eiuXKJAZ#oU$KIQ=gNJAg0F4g3#@7^Skkh)Q7r&y!?cB(iCVzLL=CFx4?;Ha+k--pt*8hG;!WpkLe0jj(}<imUk`"
    b")e?1;@ai6x6);T+WRGoZSciSov^@s`$KBYYND5F8H4>SQ7*c-A=>KNpNhMtj*-Ijk)y|1!2X$W)#Cd&S!xG}!ed@"
    b"jKE)<zi(lS!J?J36k}y<{W_FwHz0MtqK~<GOu8qRzzWb~WbYFNx?URxIqQ3YJ$C%5$p}8c)Mml!5ao@1nUxy!8%P"
    b"+-QRBN`KNqVAO??SNhR<}em>C(itSaVXxZn%7A;&d1(^t-YT4C*|I6Tk=Y%beX!a5scBt`yE%$0@uC3~Z}!O?FA<"
    b"X6>yUctRoPl<-r>(#@#>rvo&t&?Kvjb?9&!0yX(;{E3;{>`7udUM3#87M%&hVLztOo;_6K!qrUN%%m5!v5zO1+S}"
    b";SKf4ncR*JRpV*0th7lWk6P&1#Z(lq?dWEPRteiY{y(1R~2ehRG#R|ee8b?I&RvPQeEqT9DGEcm`7;O!YAT3Q)d#"
    b"od9DpH8j)eA*+xOy(MQ-|njbkZQq9ndumI{?(B8;D@bQp=D7H*jSIKClBRmpzO+2XP`0~j0&ta3ey4|5eVZa420@"
    b"_NQN`>TK#s3DpwnWnGXru=&{*j2+Tb3&w9mE<-O=PM3GVIfKc=6GAVV+3Hg|7?h(DtM^I)bIRa>yE|t9xsKP@6Bq"
    b"zvdMi}#(I^u1X*)=QljNg7G01I(V4uJKW@nSEoCT&gehI8myrvW0VQMN!s6f8tsPYTkspT)3<+lH`<BgD?@J#&au"
    b"h*zawI?3=Qp?jv{``)YSRV4;`VROccA8SqN5t|K^8Etln%DZKllm21?_#L9GxB($ZyIjHeTld9`kqeC`eg)jW0Co"
    b"1%m0#+Lv`BX_l~QI`^jo{b5PvvFi+?OdlI2Q*EuaZFcRhhnM1ZG?){$SG?p|QSGm8=j*+rhe(70tI#2uufqb2AQX"
    b"9)o1^SN=e9Td)5x*Ou-r|>>`D4exe8!Ng`Ge!_GiUZnrHu87V(ogWqM}ixsyn(S^;XNLRHXrKR?S_C0$LESQ?-Ou"
    b"90uC>FE8#ep5*<A5<)S6e4xI}t0JNj;wlZs&Kz6tK&c06!$3d-2iq~NlGOjnx)O2aTO}}ecd9-t3mg}pFLhR~FEQ"
    b"hBh1=mIRc~M%OXGc<%1MjzO(??Q&Z+Itl@%;U1x1290^yH5~?DOb{sR=S-tZJ9p7=Xny*~`CUZshPt_zB_4X*QGN"
    b"K<{?^JVRf5{EwQXv_G-;Kdra~6*q7p>X+=;Rd7i<^oYn=rr1nij^raECPr#@$-Q3=1Y)T{CjE>Ww*<ZvB9rjPO(i"
    b"A?Mt|}WdnP5X6?xXig)0t9yKe}~wO`feRz#N!CGjB"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
