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
    b"G{&3?FOK7+X<9Jb&%kQOwl#9Fqx9wnu@(H0!C2gW`(YlNujkzTfFe;G164ksQ!3iLuYCr>0QbEs3_90&EsqY%otY"
    b"IFX9J7_5oBsQIG@X-p$h?@FKYS~YOBxg<f|V_sLDnI|5ga9ZY2R6jDyOfX;8*ZT-@`IgxE~LrF`b>SJjnPhbmCBr"
    b"daI*D=k`v`d59bJ=N3Bfl3_N^&#axiIZLBr(x*oo-PKeNeN%3gM}@%m_<os$!1i-T$`yybqu@j0-IF3jrzrTF|oB"
    b"i@3V7;vRVy2(9KZdMbX>TBA(~b6pKZ-Xy=RMFW=-66fM>`U&0oR(-|546`*>xM2+h`O9z_-f|QvAL05^y4UFQ!$I"
    b")KT<hm^D?aWoJXJ)l7eQ*7Qc%;395wXF7lcMF0FP7ircO@Lm<N5(iP+U+)_t=VwPKz%o`e+=0`q3((WPzZ47T?oi"
    b"xweU@wcdfph`8tg8L&*BS$qCz-kj~JKz_t(_&3c)IEP%<o$YK1A~_i~^&R7qK%o`(Ci1*j(^3NUcYXJ=V69Pc&Q5"
    b")pz)wSJ<86}WEoPuLFwh`N3Pt));Ta>Z`_e}0+37qP1Py_+Yrw|4?~#{bDbI#A5yJY5s?ENLhz*rH<k|s1E9X@mM"
    b"UDlt`^s9e1$1fEH_%qAC0zN(rtT@*t&t;%l2x7=+R&qd6=PD=Sacz7>%#g)=UxTjcOikqlqu7;N!EJ__8Dj9h(Y1"
    b"g8{rv=V>K9YkIEeYq+%u2!k}q$!UbmV$(VV<%Poh2ctPiJ=|mRF(;t(TS|dbjmvvdXJg43SvGD(#DjPaZYlS33J*"
    b"U>32kLhwyB#m$3Q@fOG?oXvLX*9AI+(LMwXgASgx)m$@(S`dd9Y_5t=a)mPDK!$alSSQ!G0V)UTe%V$Ze_gJ^ro|"
    b"qJs*RLf5`M72%JP)<Jeb6c9kDMZUWCRzmU%Mw6M7LfYWSr~>#~+h!iC#KV^lAw{jkrgfnq-8n@~{_@i#RiUPl6u?"
    b"7g#WSFPcg)lPY}=wZoz8il%-hg1-@*fRHczv)k|wJ02FuW=@k*wyCNJCp0_u;VYP~>ExO!01PIUKCR5$;PU;6sWl"
    b"N(80Xn|C{9n(FW3xE9j)L4n_$!ez1uLh)IxUKDJr`<hMvkQVTx>bTpVATZFF}`{SHvC2Ja=c>bn~ThveJ%(rG2}#"
    b"EP29V-rcUpdYQswOxyD)nCNqrjCarg7eSe7y9$KW40>g(xd6ms4ZlY!Vm6XS1q+5A1ohN-dU09<4u%62MT^*%Fz_"
    b"p`%DN=qqB7WID@9hfg?pz07uIG8neDfieJ>TYyFacC8uNni?8?`jvYnXlwu)71sLg(|lg8UtoJFu!Msk#;59gL}*"
    b"+Wr?rJ-})mXPLN4%g@MzwUvw062@%Y4&y+4ZdU`M4*Pl{EC$&+5PR`=_JQ0Y9(l(va<pCR_prQ3H~_?2R$I_0$VE"
    b"0V=Ri}Uy$+tAOL&#|p8IN?o}od5y~~BaJL@?(ixiv&Aqz<6iDd~WRV3VQZrk#rmZa{OWtCZjk8QJ2;e0IBWRX5kk"
    b"yDuux-X-41gp}Kk*Ft4^#"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
