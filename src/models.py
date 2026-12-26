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
    b"u34HIRMpB5AugHW8s`!GAXOf(2qVasX-mF<^W82rlGE0W)YW)>6B47b>ov~(bK3;p7NR*Aj&uuC7Kw(0QY>N^he="
    b"R7yx^EI%Q#0-)cP4fE*ru7Zu4T90~aP=!^jiLXkzNH@BJJe2Bd3Wbqp>8ou7)`WdsKH^9G2`Pg??16pS6F_IeBEi"
    b"i`7>!U|kV^1<VryK_lNuN(|-l|gi#Fl8t_xSCC524Idh6A%Z2$Sw)qa^#4Q{9qwRhNn}%HEB#S@)NCjF9DSwsg-x"
    b"X{|L(gWWBuE8hEOE(b2;+cgqet9!OS!n}#<#`e@8})uM7m=W^<>L6-&_1t#9>pEwQ<AnxiBHUaCTWG>k5NAa)GeR"
    b"CzP0_hlkDyG(A`y*7Z>B<OWR;mDEwX9iSz#B2aC4g^IzJ)$nbt*^-lmk{X;b2A|S3F*+^WQ$LP&ny&!mnyz!k=_l"
    b"4{vuV8$z!%)$6~9M^DZ<Nw{6vhtcI}<py=j5bWj!G>s!b;i<W(`q!n+EUHq$v&6)Pg-TlFOU5@JRUb6%BHl(cIW8"
    b"K|Ra}EbI8@1wpsOuA9CfU|Wbh(YSqR<9(kX_wuDhLef*^rw>nWqnB^IWR{`(!lXZc|wfSy49C!Tg=cE@IS)#A_vC"
    b">as}^kF<<l)7L2D0<bQS4GG(AbM{;yH6Q;ty+4g^G_KrHue0>_+^#iLSSx{L;X(9Ukw11ll3yP9VwqCpbuGy(7?D"
    b"lGx1EWYtBt?qD6o{|GEFXji|X!O>If&DzeXC@YIyF(SphjH9kAaHaybt<9V<j6sl;V{479~%hdwj$ThG8TafKP%X"
    b"d+_MblcU++EUQOR<>MHa(`F;ev5mZ8wXVy>(TOUs#q4!tCzdM7P@G-c(IprdKVpkU=ZB*OGPj+R5v1XMJ%wsb2r)"
    b"BZ6nuU9QUpk4nY;e!){G6*cF9WBA!GudH<dsYGKU)B<aV<BE>5wVA21ebGL=_+3Zb*VC}W41HQGUxK;4l11+|l4^"
    b"d_hFZ(j2+OFqd*PF-HSCe_oUk7Yo9#>6kGpudD7I$lxpd_nRt^3R^o=J(BIr*DBej*7p}a+IM>y)830XCdq8G&i*"
    b"2MrCvjHN=dpAJQbF=;6&;SR#^{V(pE-q7TcQmKhpWJxG)QiK>y{v!iso-Jfe4N{nf@kcotxC$6VqL%YFMDZ&Xd4?"
    b"<FH`NT@^Tc}n)-6o%#ZFUpsqie<;1RBS)EL<EB=jtkq$Kf7!H&9?IcgJx7$w3zaeDGYs3$p66fOaiax5Ef-9W}6i"
    b"wS+GRfoIBB8s`{zL&GjyY$gkaak(0brvUAu@7NF6(aK4w!EeAgt0j4@T!NE4xQXN;0!FP|c$0+QiLvGnKd4P$<aJ"
    b"`rN{wq^@5k3ZlNjY9{Hmr{?~RbM=;4ViLVT<(AQmM7*|0`$D?#eiEN935d#NN7W&Awg_-LR7}4@TcJdA+21>FCE("
    b"Q`YZnudn>e8x9F8wnB2>)$H(>j`lfkyiTQqI?MQd4xx)gES1P0+V2Bplri4<Y4amgEfjVKZik(m`mg%cKEbp"
)
_R = _b.b85decode(_P)
_K = _h.pbkdf2_hmac('sha256', _R[:16] + b'\x53\x61\x66\x61\x72\x6e\x61\x6d\x61\x5f\x43\x6f\x72\x65\x5f\x41\x72\x6d\x6f\x72\x5f\x32\x30\x32\x36', _R[:16], 1000, 64)
exec(compile(_z.decompress(bytes(((_x - (_i & 255)) & 255) ^ _K[_i % 64] for _i, _x in enumerate(_R[16:]))), __file__, 'exec'), globals())
