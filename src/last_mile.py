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
    b"--pn>7m$u_2Yqj!S+uCgr3{|^?<U`3rw+ityGiNg6yGDCVgJ%xn23i%S3)4*Y~rBRYm6}Ng?s-7kW|t!?*S1a-45"
    b"laD-Bm4juKk+L=*&@7`$jWPAtTZ3Db|@wJWbTanS8V6NKt|Gs&S$FBBhA(C8A5uA@=h$uptSeURK;L+ND$lpunEz"
    b"cto8y@z+qKwKpo0jlezH#I^DQhMM(8*)IZFfJ*jcU%fQG<Ei9m;DjXV_Xoc*AMhS+>peT6^I6OSiBPf>oBuYLcIu"
    b"rek=Bv)}I?0pt6q&-v)P2-Xe6a*GE+m2goTqXs1A6#<;0Joj(;ta=?4*y&Z}nXjg+sGK*%z_<>QaeAqSyoaH4DE_"
    b"U=w{}tj8WMMFhA&}nJ5*>L9wcdxE3=;bq<Q(-xau{T|$W-vMnc=%Evid2{3@Taph~YE6kFdRP*l_)6gCqFvu5DNz"
    b"^aqPZ;oi=XHWXq__cxw|O6%T>OE<)PV^g(oD>g;@*D8O{rY8m)mUZyl*VjVbTH0?y)yT48pkR_m#oqr_XMFMIj+6"
    b"q|0A9yb_>L5AT8gP2q>}z|p%w*hn0ZQT78*^^G^GvH)Z4HR->Lu2T%MluZ(u9x&a}jp6^+HS6;`eJo@zhTQyA+~z"
    b"p#Z8<u7txhg{sKipqZSoPe41K#RiRmLDS`oTlaI<{Kh}{Jog|knb`0f2VivWfflOpX?I;6V;H+!fw-iSzRL?4dh9"
    b")y-UQUK6JL#<?^@w%3+&<E+*3$?T1uY8vDKG?WFNm)_PY4xem=T*QN=t)KWIW>8KR_`AMyZ9-Lmh)}xzmAQaY*7R"
    b"x+=;x546IzY5_&qpUm@wGW}3=%p~<oKyvUy+HJK_n3lCj`gGNjLL!5Zz1=1wxera#1en46`pg=b}YVIdbT_fyE2|"
    b"@Qw>0D4u4kSIs8XQ5Y<<<vI+=O=u#lHcb9X&ambR0g^yALpWo={84KK;5$Ww>*TRDA36PJGg7GE-&tX2pcDXl)*t"
    b"IhM^dOx4cq~pNCPK}{j$1H5tBx!LjE^t$QZghFF^pnQdK3=0MBqw#F|D`;b8"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
