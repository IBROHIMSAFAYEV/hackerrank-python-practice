# HackerRank: Heros and Heroines, Villains and Villainesses
# https://www.hackerrank.com/challenges/heros-and-heroines-villains-and-villainesses/problem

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
MALE = set(words('T>t<81poj4|NsC0{{SGEY~*h^RnbMST{vDAFaxz@;^)}C4f8<0b}x=pnX!ETqf~VI*mGeMMSn_)rE`#K*Fd=5_C~X&^U+!&uQ_Xkjx->nj1gS3s;TVM=xQWVMGsy&^yAh+#$k>BI_D^a5>PBR;zh;289D&^*KCnEpScO2ltH&a-3kVIfZwuKwb%8!?ZY)jtk>KMn4@IQN#`tS-oqo3XoYh9wEGF6=xR&0PP*-|0i*oo1^*mK93KKOWW(soKve%v9%xZ50`^gcEdgWHIBiF8i0+);_JHdd9dtTT73Qh8$tL?87R)iJ?O%fRQzy+7qf-i{t-D1C0z8x;5FM`Vq>VQsLlv?I{k3>JU;i7r<leAlv>m{>&RLs54pfr^klO7;*ZF$5%&MR0e~{r%1z;v`{Fh;uw1TMwK|lSEfje>4a8z*gYAkuT-H@nYJ2Z7^2^HF*{p65M&3UGIGx~C*r;&j;ea&o0XAxcjodsa;UhSnVX-l)>-Ip_;FPRJGBuzQhB?Ul7N$NANPDYP|Oc3*V?ZcHkSkV_LTOxQ$PSY*v;Iv<IZPNsSUmGYT3NkzO##vzx%YYUssA(4&N9(<jW*C`rVpk8{DFq)c@r{?=XYOCbV92{E4RfrLbkkxV%6@(K^{V`QM3>lbe3UOAo?LFhsBpIEtb<J%=iC(m>X&cK!yR;Y0kX@zDFnlTwnk*)u}xLY4NoP4QUlzG<60|dB&F9^)Z3>78CC+|XjbCe9rKN<;V&MZA)6pt?e4n}`sH2M_TijfjdZCSP`X4_4+oPPOq&M^Uw&^L(EMI(lIF0OL^x|>#aGX`;im7G%4NnrmpxasKE1Ra<LBOF!MIJpR@X$_(gkr5Plug_HX0v;A$6Hp4F_Xs?^zLF=cexL9azv2bqWP#;b}!v`j58fjc4T2A^i*=?>80{USLrP#aaP$xX$t<i+sehjREc?QdA`YG57W1ny+2AcXMgG<F*SAbsye^Ww<B>Ts;+sPXz@ONPWV{v-d*%l=Pe;H2}rDPQF*$b5^`-6>lkQd_5K~0PavGP9@c;r1y&rnj<8J9WNZ^bJ~(6Efahn$-aY|$RfRDe~+Ml=s~YMG-qb0T(Z?gG3%ylPq@_r%k^yNeoaZ{_iR+N^B_b9pw?iqfj)A+Yqm;9%mvSWHzTc@q1rs#TYzqY4XQ2Nirq|&6ArLQK`wY?*#3Pp3Yf&55A$*DvwVW><y=q<YXz`}$-9oWPr0J^ZL(1%?{Dhha0_Qv0Es5gK3IS^+|7U-DH`!HSLg)Rs}$fIP(fzc%iGFV-fX{D(2$5o_J!X~woSm^K6#u*z3SW(ZD?C|GV5}ndoa)UQChbclXuBzu)rOV#sh~hI{yV7gH|!>zDqvgqe^?4@}F&?abQfmCH7Pz;AgqlK8K&CGB9PmHKk7Y5qY`x@(KE|pGe~on}DB&Uo~o)+-mWtPL@jUXkFrx@o|@lbv_WbN{5K%|9<kl;MlTJb_9-|G>oZYjYHIrZNIB+1uyoeHURgDhF`{~Pr%(GzW98t6YU2uBDuUP55{FIC6@)B>64_VHQES>h~-DFK-~<=+hNa;%H4vC)kgS)wL4Or#`9`WYN=+n%N0GQ>Rp12W*_6_B9Yy%yMLYb#f4Mzm4!YBmXBzoLYd0_<DHbl>raq^$iuJcsa!FH7KZq6cokHMUp!MOu%n9a3G|ENGRf7<j5wpfu=KI6O_?^1qwvThoUQ_-aZ`vEmA6~v0AR27h12okT3(tqjxy6g>v|#UQ7Yl;bVFP-4j%jL^WpPKX7h%wW(a_X0H|;>N=7*-ZZD>R&JNdZbvK%_uvjj~VXLh)b?(0K%4CmmVC^5{IK@XJ4iej$%DqodCKtz)F&}R0r)LYhNzkT1JZr1oghSpZ?<VZ=iLpa74lcU}R<i)e%1LvCvkeCG9%yw0^|sM6FHx_$6oE~h?5&{{1zHU>e!Q9m5$Ts6Mmw08G;xo)UZY`+l<}E9Ff`7-I)?a4lL8$+W+#JWxa^1uz@&)Kxu!Odm7wq`+r<6KhuN=_6!AR-ql02O8bF+xMo~H{9&qkhkW)&jx46dCc+vdw(WI7EpfQG3oPWOW9cTAiCtJZ97oSw;-J_x%I~@FtE#W6HUQyhM&dP72&>@=|oMir7+7E$%o`VmI=6#;8;x-Q3=GZ@hxCfJYCZ7*E6%gb-hDmtP^uSSm9$MEcfY}#Ylff%s){IY)Q5w2y8~j=IX*;<&-EW3$GB+P^RU}!d{soVNi<=N?bZ0M6V2YQ6Mv^_0Cno&gIL~L%%~=scQCDpJn?+|vXqyC88RW86bd^L&un+HoIMF~8hN*YlSE*j4rlR%4;wRzlV=Unb>zjh+6n4ZBWIi#^0mvxu_@Kal9?Bs47<GINM_AH#6m65UG~XD~WM3t;PieNO_)=}~_J$sR6bnY?W}OAfVYn4C0_H1ydhFkH33Ms1een0S4xpPXei)ARoGD=Imi>1(G_kfPSswAdQ7AVVThQghLHd7d)r|-4%O}KW2#!(=UsC?2a$n&HXO$PxG`kyk!_FGdS`{|Aj=5BMRM-~0hAj7#8R0ONq6{4uP~|iPx1HJ<=4tjQ*10`LwjpuZ!dwtww1w-^FW*O1v0!eWI?RuISpDH&%vj*QCA8GDQm)ZM^^w5?%z)b%$6%{y0iQ2~|7Ad8fk>=hVLA>-^AFC#kSY>7yM5Bxj91d{`+xemw*&'))
FEMALE = set(words('T>t<81poj4|NsC0{{SGENLXb)S|&|%*jfVlP<OC%r9TN@*mbftNGC|bj509%{|NA(5Lc>@bOR@OrSYCTX0Pj+e%n}xOYpbe#A~x-5al2itgT5FyC`*KVW;CZ<iqY<%}Ft!MN`v^g^X}IcE%N#;nu85vlSGBx5ap8l|Jr=YKkiolg}k4I@?lgSshA1e)4`^JE~t5hYC4gI}mE`B>m>B)^)KIDsjg@WK+(Tr!K8t@M`UJDx!_Il47^~0|di&XWV~grMYA%Kp63QCX32{eU``qPw85O3K9Wjqp6Jc3o^vn)l~K0J6M>WetR@=GI3N&t3(wi{w?A(#M#f#iHz8@w126{B3%=F91feK0RGAl=@N#=hrR>Dxajynuw-abl|8Enp?F*46r$?HtJjeeU^oyJknijaT}OGT()T;mv)1y{DF9{)1hSp)*#1t&J@AGv@oR^eHbhO`jDpc;x6c&mehH_;42r1zB0oFxx#xe9Dxv`zouvyeEEwCkJ`jXlA8IYrJq3)N5eNqBi6R1}`)1t%$0#<(hS{H1;KR~WU^Vwv#S!o+z0c{?uw;MP9^1omlJYS7-jpI)r@?GIKa&?8GlrtQK7LdkE%nJ4KXgQn*wbXO$&!+n<GbDSHy=08@x7%c5tFK8I08atkD|c<tYhOamOjd%X2j-fsO@V5vJel`646o3MRz-D5I@dH;Fo#}K<Xd@-de#lGu73BhxN+1gYgW#$aH47kqHCW6WMQ=^hSG@JJX26v3c7`ELct@o4UC(YNxz~{0lg(;MYT|QHcyVX{h?NcUF$PP@?pHXueo1#S;XMjfW<KP~#1zDPGyV5*X?l&JITWO9x``XfATvAh0!Y5J|fBs<!D_47i3sanHYI_QVlK$+-<=9W6n&kO0YWvm{4a_;^kq=4wne*mF=UIzW|4vF7trnIgJLuJ@`n=iw(jIUSY@p=V}B;}@ATJc^{hmR#-g>m=;ZM4QXr!@mc%#o&~&!2*zxz7b`MSbjz0)GBLyrFyl@;rI}9jZQtW0nnfw4OXx0{@Q)jxfLBhG<qgc9T$sGHljlbWwSjN9X4Hi!&D%8cx>eZe1Y{@;rpt+w%}UOaKwa5W1?7x)VHId`Pd?A6ilmD0{a}A@K(-s&XXdz21oWj@1l!7(^u0dwfr$Xt*x+zx*Baawx@o<?v*-i$ZnLAd`^4HH!-7>LPqrCEiw<(F=**!>gaHr1!mTCBVBbqX$#_E07dd&TD+Obx|~Di4ehgk`*<nyrz`^byu_~vOxq;LT+YQ{N^|iLF5*HZUez4lPVtD!l&Fnh=ewTj#m{Mk1A!h(J*N}d8W}C}*h}|dVXL4FW!tP<XlumdYx-Fg$Cw#*d2M@sD;Uf=ZhDMRHji>bK7@|%kr=`-uDi;crbs=>C9UXivN+YZ!iQVr37~C55E`v$Sbd!nWOCwFH~Z_q+EcD{r1XV8Bh;24$3zsGLuaoVavTQ4;$%#^jjfs~N3tH*^btv7yD^8pKAKhQ6l2#nxqG0+w@F!VoD{o%ElpC*_Vi`1wD43>(2zo2k)-lCMKw6&Tw4tlnq%4H<N|-?VB!M834~iXbqGDgN-v^t2E2@m6eq;6A8wQbA=D)1?;e;BAIP`3D^23W;CFb~tyUM#<32P3U6@06(zR|g?lmrXW&C%zOS*!Itns4GYPO8MqixXK^zJ&x`=fON58+u6G&b4!sEu1J{%HFuL|i}xTZfb@|Naa{sRaL#`&#J;y7j4kOTgIKv9V&t=@^tn_litu@yX#CHdhIXc5!;ocU5mSY=>3cZnzEeJKKcbw+)O}w3#Sx{(}n(8Nz5M-WgHJKo<K%5PcGVvEX4z?NGlZl%ZAqTefES$wJ<U%2FoYsqB<ygt`{mFg6ZuI$m;9lJ_Vb+q9f?<BAPqg^@&*rB7j8Lb2w(dQG4}yX=0|Hk_%<NIgN*=I4+A5cQ3*e?M6Qnei<EfzHy)4B>Z!y|f_&=^Zl~?2KitdDh{N&WW8csf)Q0bAU_FOz&|m*ivi12Y%daOb(%_+|^05KH<&rDopkWRKkji2A3HA0>D4(xLq+IQWX!21p734R}8&>$2gx=w<<6~!hBv17_E<uUgxrW0DJTIAu{hTZg}eoQKu}KV9KZ4tt#%v?PBQj9t;ktKDw@<+PI5=y(w|l1}iwvvv}TI&`BI6V=pQzqHAzWmmLvXAOD?0B-P95tI1q=^JFHo!**cE*x5=(l?r{>GhwREW8(Pm@PvQOAEoa-l<VHhrqJIbF_Nk}?B;%`mol#v?S%+c)j}NjMds5L6vdkb7Coq3T>@e73&BNdr|$KRIGdL?&mFBrpg+Jsv>*(p`0k^}5-oDL!8e$3$C)j}2y)j(Qpgo@BXvJPbQT2F5JHXq{V7eLA<#&C3;vOTjoZ<|*P$Fv0-`Zu@Aaim2FD_45?ztixYz|tnGBdWTTa|BCncQ6J^LmLvl$s89kS56xEXax*o<pX_F|&Jz1v?iAsWz$Chr}*b?}6X>V{<a#!kw=yP@sRLIo-J+V(<{#F)BJBhOAuRpx|*q&>9s-dYiReKDsh3|>o;IC5_*IRkF2sI_8dQh-J!FH)*Zh&bB#aJJb)JZCzSbgsZrv9HL8nG3T?H?WUd(em8&J|Knl!Zu$indWvQ#Ru03=D9FKj-Iv`Knic?Q6}ljF*kv67lcXu;Q>iSIfZ7vcEtP*Xfpsq`~n>OmE1PD%J#%7%}fBH{Ho-N>b8Lse0DXo)=qNb-oIGFY>W$-^OY|Kiw74=HeyM=ouHIYhek&9xvrk1IMq=o40F2JTzw`|(Rjq8hi$T+QD&|rpgd9>(?HQg|ER;#E8ZxsB)2ln^c&UX<fOGzc?B+s4%chw$gwvvn6yF^gog3nY*=XsiTi1v^Jp%d@#d=z)s04Ls1Sxe`Wc4pHwM0Vn)te)p!wMS>yY5$Qe+&^Q2F6!cxQTWfr7+8Gvmuq6;Gaq^ob^%2;^`a^^J}U_+lKR`H-S_bWaWb>c>nBgHkS$sh$XcKni8d!8SS6#?Eu?B}|F@yFBT)N`whxs-b&QUy_yAqt~GA#(#xQKwGXY__auTy}enhVPP>Hxj8~Fc6A#*+ma>*VcMh&>jok6TpkhSwVcv!DZS^Cq>Y!bRt1L;1osevX5Yb?CVOcRi?DI+$*-qF9|6`mD!Yc@TI2~p?o&LN!dkKi6R-c|;(5|rtR`Yt7E`rKLmop*Hu@e)xYI520|$Aadz%n}ARzlc%n<1G80(UUQtF3#2IMC>|F$5n&*v+!lr&G#`fSYc8RZrY2JwZ~nMve^fmm&}sz6~Y&(Zt@QzupiPT_yLd%%t2`pF0FkPRd0ipTnH#NOn87_pzFGEVrP!X5QvJI^^|ln32Jel}3BhJb_f!G*yp0dH;}Y{$SEUXS`6vfnx`$4(SX9vf?_jN6Cdm(|J5Pf<7G1h@bFfe`Qc*ZZkHcijX1KO&0L#3MmLI&-E>3MAhc4aw$b^uj5L0iv&O6>I*LX)x*1ye+VFYmp;apl++LNik3DXQH&4oHruEgk(|hgxvn1F$sf10z&m;<#!k??J{2HUg@!cln1%y*Ax2VmQHrQi$|MWU93(+D|vxI%C1p8%|OpfhQ4TRNlREPb1teueGSt2DTruRV|+0>)uwXT0IL4LM3KUr-FEl(tuytTCxo<8pzfk(;n!o*$dxq0-80E|Q=C20GfG!PqSYDN7Q`&S>~2HD8_vz)d+bokp><|x^Lk;YK#J`7S#Ly{R{0D`+Y7f34rTH-1-}}1J$KnXz^ki_N0BE`4r{_4|0`w)Te9seqi3LO5=#j6&&YhPC1jW88{{$m)J!;1$0YA5?Fe^LIQ%~_FtRx;<xK_TZ1c~&R0_*CZ*ygNwi8~YVmF+u-YCx-6@XMbc<GBx+l1K3)_6M{j8*<pyOtA~*?5eU$%9-eMFXcV+C#3uj@Q<in07#&#=MbPsT5z9RE4AFJpU<h<$b4=@_^~_#G90m^SazchOorDpYXe-Z1(MUNBS2MZPF&^R%F7mbJxGaCg%Y1zUIpKzFUBs?6<a4>Ic{ux0~*-a#W5NzeL~*n71iBX`>tdO}cGe2)vR-{96sxHDX};q&{P$)EpWw`ODJ`b4^yU^=}d)`2=?3Cl>peDjW>{5PoT~|CR*Sex&uG6%Hs%rC6;uuWjCx=CHT3FYoq`^E+f`GNro01x}WZX;jr#VN=+cK|ROf;``ryOLUb);;A&8b4zGK=9Qo(L!gR7r7|dFx(J15MCQ+;t_~>|1q^AO%U?ZHon@HU!wq~Lw)SYU?vcqKf>5_X<6gyh0kTvpCZkRj>!cYqj&F~MIhe5ec4ZBewWOukw7EEW*mR~?IUkcuZoR0#(i6LIETcsx^;Pwp_F{C!8zS!I11WY#@=aS@COcU;*%IWg?k!R)t<F%TdaTdCzOu-^ZH;^c>G%mTf^-|9$q}zI4R&4Y3sJH@%xgH(Bm<?{U?cH-%;Hv;=JxeB94WH?4p>p^1BON>Vcra4^Y})^OHE#n+Z|`=%8g$A+I3j)#1ArdTI6l1L6W^BQz~|BVzy*g{M(CL(ulx+d^;n$x3c^eS_xt7);9a>WGB2(O+6diU2kl$m~@!zVbHEd6%>OG$7fw(GrWtaq0DdZcRDVqA=;Rsjth<@GO^x~EivZ1<O>{GnUIN3f0_hU=?r2I<xyY$%KRL+nk+m@;*HmzJFH$Up@P*q2Q1I93LS}hOgp_%#r20y9V~l}SQ6&5TPy3E2f!HMJ9Y%0JTx2N**z^k(v;lCPN6aQ`EFPOJ59m!5h*hK6?17L%*F0r-`=gClM7z>Pp5xeu${*ia7zqpPb98uXpy@4;LHVT5KRc^yM>i&Ijp(T##}Z$&u6;ue@y{=X`@4o<;uszr2W-qJ>AK$;&1u4#0zs9b+eG?%1q8+7=<2|ryT(M2Pgap#Q=anY*PnvN8G?>0EF%3ASN7cv`6wF(!gScVK5^%gHb==fA{lXrsb$5Fr_)pC)8VHvV$~2-D`e-od=9OkxFjPP*~V2kVtrljD$-?^SmXN$s=1+MC9b)QiEkTkZwuhD!j?2fQpAdV-*X<$^N(faUxq!onBd|#39ws7l;J&b>eX6v0w(>C_W?_-oSYW@|8XmpBRA8pA<HiSl##xC0E}!2=CFZz31{Vg`9Y1EC3%a-m@2t#6f}iVG>vQJ4`eM-8}|3TVXhpWZ?WCurv*0dSG^V>QS8JkrDyRuPzxzKG@QO2+1klpGUW_W~Dc>As9t_&b>I##jP7kd-$H@^oy>!+-60{(Jpy2JsB|m+us`l?;=K#p2tuX9og7Jkt!-C4c?VjM2nvDxG)s5Om_J@aOL#eXI=*+50`Aj<Zv3$4^b6Jd6SrGyr4ymB+Kb4Ktq9xS!ovNW%~%FIJ%Jzj+>X#A~tWn(;xym{{ofWnabl&JJ3jA#^bYmzIC+Pk6U}yDXDh^j8z`!M)OZ-wD&bd+o|gb(4}wbZJG|Tj;1&ES`_0k<gTf)xA?rN2=mu5GDBqZTNTQ9I4*_ep-Ti>EeAJB>)Y{EPAZU6sgL-ZW$98TRv2=bA%zNPLYv4(6GbQmx=mHED1;o*{;B{w8Nn>4_Uq46{G96J|D-}Ov|3|C8UhXM6sc2P0Jz{U(ug`AfM7V4xi>wkW*ExTW}sV06F#g9k7wzt5LT;7uu?265E6Ca9;>Vga4VITqLP8*CC=*Nb|C4bei1{ZIIUnP%-gMH2{vmIn%vHoDC)V+p^2iV{t>K^GyXOQ7zzmoBKaXG(!)odFu@M1j0@-VIoA1jh$Apu%r`dNuOEWDhTCp_Zi_p${dkdlElL9IuY%+!y=J};pH?3E4%P79m{Y$d$M0^fOfITiJRhW$BM;^cT;gANh1$Gm<J9Wu&_0V#WJ&H5Whwd}Hu;w>{=|Z3j-j)(8~$_L_jwLVNSjv)6#y=Dtt>8y3jmpEe6fGNa!Gccm*pXaC!PPyKds&'))

import io
try:
    txt = io.open('corpus.txt', encoding='utf-8', errors='ignore').read()
except Exception:
    txt = ''
q = sys.stdin.read().split()
names = q[1:int(q[0]) + 1]
need = set(names)
sc = dict.fromkeys(need, 0.0)
tk = re.findall(r"[A-Za-z]+|[.!?]", txt)
HE = {'he': 1, 'his': 1, 'him': 1, 'himself': 1.5, 'she': -1.2, 'her': -1.1, 'hers': -1, 'herself': -1.5}
PRE = {'Mr': 4, 'Sir': 4, 'Lord': 4, 'King': 4, 'Prince': 4, 'Uncle': 5, 'Father': 3, 'Brother': 4, 'Master': 4, 'Monsieur': 4, 'Count': 4, 'Captain': 3, 'Don': 3,
       'Mrs': -4, 'Miss': -5, 'Lady': -5, 'Queen': -5, 'Princess': -5, 'Aunt': -5, 'Sister': -5, 'Madame': -5, 'Mademoiselle': -5, 'Mother': -4, 'Countess': -5, 'Dame': -4,
       'brother': 3, 'husband': 3, 'son': 3, 'uncle': 3, 'father': 3, 'sister': -3, 'wife': -3, 'daughter': -3, 'aunt': -3, 'mother': -3}
cnt = dict.fromkeys(need, 0)
wide = dict.fromkeys(need, 0.0)
KNOWN = MALE | FEMALE
for i, w in enumerate(tk):
    if w in need:
        cnt[w] += 1
        s = 0.0
        if i:
            s += PRE.get(tk[i - 1], 0)
        for d in range(1, 16):
            if i + d >= len(tk):
                break
            x = tk[i + d]
            if x in need or (x[0].isupper() and x.lower() in KNOWN if x[0].isupper() and d > 1 else False):
                break
            v = HE.get(x.lower())
            if v:
                s += v * (1.0 if d < 9 else 0.5)
                break
        sc[w] += s
        for d in range(-12, 40):
            if 0 <= i + d < len(tk):
                v = HE.get(tk[i + d].lower())
                if v:
                    wide[w] += v / (8.0 + abs(d))
for n in names:
    l = n.lower()
    s = sc[n] / (cnt[n] + 2.0) * 8 * min(1.0, (cnt[n] + 2) / 8.0) + 3 * wide[n] / (cnt[n] + 1.0)
    if l in MALE:
        s += 4.5
    elif l in FEMALE:
        s -= 2.5
    elif s == 0:
        s = -1 if l[-1] in 'aeiy' else 1
    print('Male' if s >= 0 else 'Female')
