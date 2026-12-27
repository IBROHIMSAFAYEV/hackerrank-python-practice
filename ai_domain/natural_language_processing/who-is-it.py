# HackerRank: Who is it?
# https://www.hackerrank.com/challenges/who-is-it/problem

import base64, lzma, re, math, sys
def unpack(s):
    return lzma.decompress(base64.b85decode(s)).decode()
def words(s):
    r = []
    p = ''
    for m in re.finditer("([A-Z])([a-z']*)", unpack(s)):
        p = p[:ord(m.group(1)) - 65] + m.group(2)
        r.append(p)
    return r
MALE = set(words('T>t<81poj4|NsC0{{SGEY~*h^RnbMueqvHN1C)ET`VF&**QLUBcGJELmoLnbu#IZbk0t#=3b}UB)yox4)wX*`Fc7unq;)tqoJCAEq*Vb(ej3?K4lBhVUsW?+4B!t%XN%KqXeD~#R^X6WIOu?YBZv^i;Olmw9H~f?hOG@ZvX@-u@Tvp#?>#xKS6z7eA|#|`42^D*3-X1zf4NxHDQoA~FOPr@FUmZRX*hRBHfexe+R)>pQv(r__5>$bQPw3#2EE$i@g_dI9Kkl#h8x{^dr*Zf?oH>VT5??gYV3;q)n@jeb;}C1Zf_9O8(A^)tQ^q5ng;VdW)Mjn`yC$eI@@|<kMaqh4mw+OAXDn4gI&hZe|1WbU6^h=09h#SMN;Ec#H^`u4D`0^56Gn{Fo;2XoemF+z;W#dv5?hNJ$L;W(-5UmEd4KugvNUuL((vH6%dr}b}CM;V27M*aQLrid<S;dn9bKx_ASCY*1yLHb|wU_ZGAF?{K%-Kw&)yYH*{CR|8c09I2~3i^4V8l&|Q|BSub-DWO95f?jK;nL2vp2vJC$7ySy<rC-j87;hYw`ldP1NnJ4@nnY~A{VJy7dg}--P<B7|t32cxYiP5zlh<Wo&SEpl#!898&j527k`#g8P<S?KEL~LMOoSAN=GeU4?`B*I3m4{ZFL|K-Qj?D@GqPQxU409d}L<2Lb9}7->+gf!goS^>LGP+#|vk7dqa+Zn&{{jh~PJ#1Fxq&!}=BB)csH)|cAaCBfE$CzK_t6!@2||HWxm5-bj>FzdCICA!R2X_vXfF4T5@nRH<|IoKVEshox?3Mc<?!}wq`4mlA5c$h4wNN8-Rk%Cb7Bx_cQ}t!8)hb&!vrO4yPsaUu}u-td{rblp&IqFm~ctaA@Sqx`TUOl7B0;DhrHl|BHG+UU%#Ut#?>+utRxgw$DmYuyw4-Gtt=6ixA90%9@4rc+N&wVy;2C$>V_ca)1k~bh5bOdkHUI&<?y82K|}pYNcBq$N-bi^4A8d8&dHzx*D0-~N$Rvn;ne5A<SGN7r?0edawbcBoh5fI+P)>dpDaU7N}QqcgnJV5pk2JYwgP<nxk;o4w>Xwj8Xo#rJ*N$z{~j<}@|6!<x-m!jr{}Byd~(i<fC@q@HhAq~LB5P_<^Mch30xr7hhN7gWKX~txl6v+V1r+O6LFE~!vsOCW_Sd%MGvxS6Tkci^a3P!Y2M8BVM$#h!!<{0W$D4`g6Kt*A_;ki|M+{JkL@c_aJ?eqiUQ(WvA75W2lTewSX1TjVW&^%hWF}tR}GtZ);S$gu(Z3?{yc9y21)74nj0QX=F@P33OOaSAR!H@a9sFJ%BqvJ(%Vq8I(C-~3HarPPNt~C$Cx;OnA#}D7L8RTwH$?#zrVnt(HIZT;L{wkOd>*HhCi6n={M8A_uTYC6WpS~jjSYd5{G4m7qMlU>~#$nL|4D$Up(&j<UcXH%mbsKK8hjE?Zo$z-Q6HXQ;xng>~6IbMY=@Z=at&#och<yR5rXB^><ZvFAK92N<LdcSG)l33sWu|58EJ4C)^MdjyJ9jD`M)wl*f-Z(0_3}@m__}zxsfhnb8yUgaJ^buc5F!(N`41ZSOtIln@0b<~`%fgOGTu{@Cu;oe(p(q^+Z1E<rv&Qg6ibC1G$vI$)K`o4rK78)_2X-)4=fp63BqHmCpiGzi`'))
FEMALE = set(words('T>t<81poj4|NsC0{{SGENLYCxpHKZpl3r-l5)Uj)wc6CR8%|hXrRN>qXk<CpG)Ni{3brIqX&nNnFDV>=mM`3oyla^dn@5}NFjMv8DeiAP<dj{=F9YZ@?whHlkd-y|Aa|h=^1o7$Ut@K)12#^XmniLt=06LPbVLxvrwmr;`YxBfQ&ZcXcAP9o7r&Mm9SX76<EZ=*$AvLDLzHCP5%Lxk75gHH@&=lF2%*5K7IHYbLe3GYRf~yjPP%jO1nI+3N{8CY1i81&HQO(5RBpL?-qiv1$p*NN+|$(Xz&QX{DR62yv_9SkJYJSf%Yv(eS~CeiZQ+3}eP`G-5I;p(7QX&>qA87y_rZU)--v3Z`3E0rXfcP~=|CTN9g(+x_W%*YVdCDJk>KWET$YQAHgVFv$WsH`m8IA9sSuGKoURw~$S;02$PE`?g$^LNTV%ZkqgIOO7O>e3AOT@LU*vLP%g=kLZ>^Pmwh97r1`-nxb>NL}iC;rO%$lS_4&}PK>o_$oI^Vtj1e#<B?`fP``r?pEB`nt2((U~-;bsBz-*+roqo^Kldj*MC_)d&r;e`@cZel_M^F+Hb#&?8PhA4Btb0J$i1^y@xVEUn}z$tRBcl0DV+PJaL$v-S$+lg{|aZ|$6gDifWZ1Bpk!%U{m8C2^JBLmfxJf5@qCy#>`=ZLu}8{|Z^0+7kG=T!QHNx$|46<I`QP_Uq9e8R{XMlRKX<Lgryg*NDK#?0`jc(+7f2V8tdt0GS(u$oJeit@89cj<c+pK-xtEKqARvZ0-{LA~~|T7G*a6ASA&j-2rNPb`-MB9tmgp(@A()?9cn|L=h<-!m`6B|e{`xDY3%r9EJ}4QL=3x7`Hm;cjpM)||V~$iO}D9{X$*43jEpz-Ja9*~kF;sf`XTc$ar}ATMrs5}etI{3iXZD-gWn^rvOyx)yHVOEPu{0o?#52up3E62Fe%`(@RV9*g45iW++kda_CGcSHc=9wYtHoS7H@^Zo@75eIeARiqQ?`9FFUKJQ`#$+?{K8&h^S0w{L+J}wO{E!KZn@>=xpU^iOke8>sKuTJW!s_WV{RANby`s4^Al4cn4$hfq*TI<x_B3hR6i8rtQpq8~{p>Mz3ma`T1r}8`+Q~1opqA_$BH&Ui=G{yO^u67Rn#X}E78F9F3TXkm=7ANun5(3jSoh-IgN+bYtQ?YiW3a^>+fptK!NnS1tiSQ`*X=3=DmBqV&B2Lg(BcdBcagNe-Bnpw`J!CkbzZmprSuR+uec6Mm2bZ8g8`2%gbkptre&$%dQAd0ho!eP738+!2M6Z%+J-hU|%oD-22?cgerwf7q;%NPT>u8E|%qB;*uis_Z^wQ<=A{4jQXkN)}=w8Z}PMJfILrGz8RQd?lNmR)mO=}b|z5^T~glF1BDq9`ycm@uHZ<-ft#kPI<t8*${i+o`p#7D#GVZiBIWk9tS(9p*iqKRN%<Cx=xAxqqCQ6f0NwW1DaA6L(|MLW6IV&;)vV~q$>QP7e9jRJVLu1SgXmR)6Fp$4SS1tr;eNtSiK#P!jF;-auTeKYq}|1kFrHfT|AUv((OHG)+4|2K;_btL|SFi-H4#@=QEc_UeI3F_#6DUq^CPf~EH;oGW<eRp9ITi&MwyN(R(Yk{;bT@%2HH|m%W%i2V@0Sxh!&I4%-e4PV`(Aayi*RTg{#naDSi<COLN)PX)!6x2BWNPLu%Itc8vJY+z@{KvGDE`)jMF%)Q#ovRg*(-DD$sk3o#XTHJ-G$5Fftgm{mIqjx6_c}Ed5JiZljq)IJuakF#`n7XsBVfLEOCrv_2cL7L)p`l%=XJG9-8Qgg)~sogGj{!?NAkFYmk;jLJnRGo&q&I8|ZD}U2&_LqaCw(PL&8UMW3#NIhcERy3dhiTw-FdVj9W1944iK$K`Fs4iUfU;}qBu3c)YozKViQX5__hxW{XoDZp?gZ>x}=74P49kg}dsih07o*}i<L8V34#rYM6hq}4%SF4yN%8i16`E2;6b3yxZ^Q1c0b<HE44oiM&^Ak>4P9-?cyLnyAlrFI+@GEi{wNE~Sa9SDs5rMw&O&H+gMZsVC1crnB1_Up;W6>pC8qkg0G%FS`od_6=et((aOz@vqKGJ}Bb=Wjs`H07C6mVhyJ;)7(Li+^F-Ro+5xNlTZDN3+g&&jA|7*&NWOa2VxoG0@&|M&!%>R;~*G{h~_<t9B+Cef4bU3360f!DX)bZv{9~OA4;qEV(%e^E=Jd@SoTW+F8b1h0QrAq`|K&QSf;Me?T-&<b;&(aoN8QB&hAMRH~ruR|cXy<h&rV=Ig9W&IF4FaV}yVJs#L14~OYM7iDQoeN(=QQ^KK@8iD&Y%xe%v<|jG(1@63<>W%L@z52C{2gbzxDEEc*_51KfR@9IOFf$mi|F#~1?h~v4G=iuqh1EN;C3Pxvw!$^(mtWQEddxpaCATU1(VWUMU`Oj%GW=|}Q#xXub7j2!oD)Im1p{I@o2K6b(>!-zxbh6;Z7|IOHcE~k*qD9EN-LwzB3!Tahg`1*7~)03?ysC7W^Nf8fUCI|{e@zyE_}9fVQi~)9g9unt4<D5BWpy~j@56=iM7oP9f+P$|M#71(f'))
import io, bisect
raw = [l for l in io.open(0, encoding='utf-8', errors='ignore').read().split('\n') if l.strip()]
ents = [e.strip() for e in raw[-1].split(';') if e.strip()]
text = '\n'.join(raw[1:-1])
low = text.lower()
KIND = {}
for g, l in (('m', 'he him his himself'), ('f', 'she her hers herself'), ('n', 'it its itself'), ('p', 'they them their theirs themselves')):
    for w in l.split():
        KIND[w] = g
MN = set('mr mr. sir king prince lord man boy father brother uncle son gentleman doctor dr dr. duke emperor husband president mole rabbit wizard tsar captain'.split())
FN = set('mrs mrs. miss ms ms. lady queen princess woman girl mother sister aunt daughter wife duchess madame witch empress nurse'.split())
def gender(e):
    w = re.findall(r"[a-z.]+", e.lower())
    s = {'m': 0.0, 'f': 0.0, 'n': 0.0, 'p': 0.0}
    cap = e[:1].isupper()
    if not w:
        return s
    if w[-1].endswith('s') and not w[-1].endswith('ss') and not cap or re.search(r'\band\b|\ball\b|\bothers?\b|people|men$|children|\brest\b', e.lower()):
        s['p'] += 3; s['n'] -= 1; s['m'] -= 3; s['f'] -= 3
        return s
    s['p'] -= 1.0
    if any(x in FN for x in w):
        s['f'] += 5; s['m'] -= 5; s['n'] -= 4
    elif any(x in MN for x in w):
        s['m'] += 3; s['f'] -= 4; s['n'] -= 1.5
    elif cap and w[0] in MALE:
        s['m'] += 3; s['f'] -= 3; s['n'] -= 3
    elif cap and w[0] in FEMALE:
        s['f'] += 3; s['m'] -= 3; s['n'] -= 3
    elif not cap:
        s['n'] += 2; s['m'] -= 2.5; s['f'] -= 2.5
    if cap:
        for m in re.finditer(re.escape(e.lower()), low):
            q = re.search(r'\b(he|his|him|she|her|it|its|they|their)\b', low[m.end():m.end() + 90])
            if q:
                s[KIND[q.group(1)]] += 0.35
    return s
GEN = {e: gender(e) for e in ents}
ment = []
for e in ents:
    al = {e: 0.0}
    if len(e.split()) > 1 and e[0].isupper():
        for x in e.split():
            if x[0].isupper() and x.strip('.').lower() not in MN | FN | {'the', 'of'} and sum(x in f.split() for f in ents) == 1:
                al[x] = -0.2
    if not e[0].isupper() and len(e.split()) > 1:
        al[e.split()[-1]] = -0.8
    for a, pen in al.items():
        for m in re.finditer(r'(?<!\w)' + re.escape(a) + r'(?!\w)', text, 0 if a[0].isupper() else re.I):
            ment.append((m.start(), m.end(), e, pen))
bounds = [m.end() for m in re.finditer(r'[.!?]["\')]*\s+(?=["\'A-Z*])|\n', text)]
def sid(x):
    return bisect.bisect_right(bounds, x)
prev = {}
for m in re.finditer(r"\*\*\s*([A-Za-z]+)\s*\*\*", text):
    p = m.group(1).lower()
    k = KIND.get(p, 'n')
    best = None
    for e in ents:
        r = -99.0
        for a, b, x, pen in ment:
            if x != e:
                continue
            if a < m.start():
                v = pen - 0.55 * (sid(m.start()) - sid(a)) - 0.012 * len(text[b:m.start()].split())
                s = sid(a)
                if len(text[bounds[s - 1] if s else 0:a].split()) <= 1:
                    v += 0.8
                if text[:a].rstrip().split()[-1:] and text[:a].split()[-1].lower() in ('of', 'by', 'to', 'with', 'from', 'at', 'in'):
                    v -= 0.4
                if text[b:b + 2] in ("'s", "\u2019s"):
                    v -= 0.3
            else:
                v = pen - 2.0 - 0.9 * (sid(a) - sid(m.start())) - 0.01 * len(text[m.end():a].split())
            r = max(r, v)
        if k in prev and prev[k][0] == e:
            r = max(r, -0.3 - 0.35 * (sid(m.start()) - sid(prev[k][1])))
        t = r + GEN[e][k]
        if best is None or t > best[0]:
            best = (t, e)
    prev[k] = (best[1], m.start())
    print(best[1])
