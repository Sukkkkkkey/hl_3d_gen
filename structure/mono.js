function loft(s){
let V=[],F=[],D=s=>[...s].map(q=>'0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_'.indexOf(q)),P='0___.0LE_n__L.0i9xW_sx_i.xDlgRv0v0_Uzqj_I.0rP__x.0P6qK_ehns_N.uEgnSu0u0_S_nuuS_7.0_7_n____unu7u.0rG_bwsi_PvKocXtGw0m.0g___u7Z.0__6.0_b-sk_PvLpfYw0w.0uC_s__y.0uv____yvy4p.0_iq_3.0H__.0LEgg____uZuEZ7E.0KDrW_or_K.0_Eggnn_u__7.0oFu___vIp5m.0_n_uS_S.0__X.0t6_q__6.07E_u___.0u7_S_gLnL_L.0v2_y_zz_z.0ug_hx_-.0_Sv_b.0BFyr_zd_9.0KZWets__W.0SZ_n___.0Z__.0_7un_u7_7.0me__B.0SE_g_un_u.0__q.0XEmZx___xct8U.0X6_v__X.0__M.uEZn7u0_S_guun_E.0m__.0XGvW_ly_X.0__g.0un__7.0q3_Y_jQ_Q.0qA_ux_j.0LJ_q_yk_D.0n7_u__u.0a8sW_ts_a.0S7ug____uZu7n7L.0x___u4r.0xD_o__o.0gIk___vKg6f.0u7_u__u.0__D.0ZE_g_nS_Z.0_7uu___.07S_u___.0v2_g_nj_j.0WA_Sxalno_W.0LEug_un_L.0_Z__S.0q3_P_dD_D.0Q9xm__Q'.split('.'),d=D(s),m=Math
for(let k=0;k<d.length;){
let [e,j,...b]=d.slice(k,k+10),a=e%3,n=e/3&1?12:4,H=D(P[j]),z=e>=24,f=i=>i%3
k+=z?10:8
for(let X of e/6&2?[1,-1]:[1])for(let Z of e/6&1?[1,-1]:[1]){
for(let q=0;q<H.length;q+=2){
let h=H[q]/63-.5,r=H[q+1]/126/m.cos(m.PI/n),o=V.length
for(let i=0;i<n;i++){
let t=2*m.PI*(i+.5)*X*Z/n,p=[]
for(let l=0;l<3;l++){
let u=f(a+l)
p[u]=(b[u]+b[u+3])/2+(b[u+3]-b[u])*(l?r*(l==1?m.cos(t):m.sin(t)):h)+(z&&l?2*h*(b[5+l]-31):0)-31.5
}
p[0]*=X;p[2]*=Z;V.push(p)
let A=o+i,B=o+(i+1)%n
if(q)F.push([A-n,B-n,B],[A-n,B,A])
if(i>1&&(!q||q+2==H.length))F.push(q?[o,A-1,A]:[o,A,A-1])
}
}
}
}
for(let j=0;j<3;j++){
let x=V.map(p=>p[j]),a=m.min(...x),b=m.max(...x)
for(let p of V)p[j]=(p[j]-a)/(b-a)-.5
}
return [V,F]
}
function scale(c,s){
let m=Math,r=()=>((s=m.imul(s^s>>>16,1597334677)>>>0)/2147483648-1),g=i=>'03`0<o0\\0k<o\\\\0?`008<o07c0`30<<3<<0<`0l0040>0g0_`o`01<`o<o0>mo01`00k0?020>0\\lo``0?0c`o`<07o_4o0Ol0<P1<l?`4030>'.charCodeAt(c*2+i)-48,j=(s&7)*2+c*16
let C=i=>",vnX*Uur&`+`nQ+`O=V$LD;JRTLKTdLDZ1UAP(eI^YP3kHVgoNpEQCv%)&RZgt=_i(+nfpnufjp@fzkiKMpm9K*61p+XR_<TcWl'btd0kqa<eE`_R4J25rE$T5>3I>5eNIccHuRs^WNYIF`OFaLzE'S3GpE$GALp,{v[v@2T+q8*v@vM*@*C'R.l(_+I)=(_aYPpdbJVi<_iREGQs9erI0URda19l+HxN*LER'N(VUMXJ-QIvIvZ*V3LvC7z1|+a*|,0,+-m)w.?*N-mMkLdH:MkJSMkH:QdO4p'ITJmS^ML>-6/[]D{SDTV]^U=Mpdhf.f1cBhvcveYoZdKS5MVSe;|P}S.SnOp_:WC`n_DpK]$cgYqSZb*MZZET)ILe{Z1PttICt=mm&.>B}aNNNVFF1J?`sNpJ.oJIAENICENHoIAENHo8'3N>hQ$3W8Ms8>]MQFd>f96J`OuFdY4>m?|?w>mA3>mC9>uOjHu3sX<E43eA]q/tC;Gp|40soscv]nmK<aAG7RUftRBVZkLL<G>QMQ5FvI{LxF]G;RZC?MOB&HF=*B5pGkH7Tn5qOpPjns5.@3@-,37-,.@-,377{2JOD7Q9'=V5_=Se|)He&VJ=^c*7>o=t,+riQt,lGlpuCj/0w+}7Y0w7_+x7Y2]ZSO1+p3|tzTl+QHJoz1zo2O7;|mU2s*ZFVG0JUCkHlE#FVKZ*l&B/A&B*l&H&B/9&E%C&x,[%;%C&x&E$k(5$k%|$k(1$k$ki(lPe`ted-i(i9d(X`N$k4S6i3Fdq+P?d-oHdslC;xjnd%0sM8M8I{P%HmMkLdT'DOVYK;Bg7fj{BgJY()%m+K)1&|0S%m)4(-,0&yCg%z+F+L%oS4R$X=kSPzRhTlO0".charCodeAt(i),Y=i=>C(i)-35-(C(i)>92),X=Y(j)*90+Y(j+1)
let a=[],b=[]
for(let i=0;i<3;i++){
let k=y=>g(y)>>2*i&3,l=(i+2-(X/2500|0))%3
a[i]=[1,.87,1.15,m.exp(.37*r()*1.0)][k(0)]*(l==2?50:1+(l?X%50:(X/50|0)%50))
b[i]=[0,-.22,.22,.55*r()*1.0][k(1)]
}
for(let i=0;i<3;i++)a[i]*=1+.053*r()
return [a,b,(r()+1)/2]
}
function generate(c,s){
let [a,b,u]=scale(c,s),L='3k06R_EaQcN3YiD_QV103CWDIjQFN30iDTaV103CIDIWPc00UC_XVS.3k0HR_NaQcMDYhM_PV103MWDRjQFMD0hMTbV103MIDRWPc0FUC_XVS90T0fgHj.3k0PR_UaQcKMYfT_OV103TWDYjQFKM0fTTcV103TIDYWPc0OUC_XVS90TBfgPj10W0VZPW|4J000___.40000___.1J000___|4j000_d_70RQha_l10RyGa_l.1j200_c_400DDEao70SQhb_l10SyGb_l.1j200_m_400DDEao70SQhb_l10SyGb_l.4j000_g_70RQha_l10RyGa_l|4J000___.1J000___|4q000___.1J000___|10070_d_100005__A06bXPixJ0t0tzLz.100B0_d_100005__A06cXPixJ0t0tzLz.100D0_t_A06rXP_xJ0t0tzUz|101T0_b_70q0rwWx7060rCWxP03X2C_zVS.100P0_V_J0q0rwRxP03S5A_wVS.100U0_c_J0q0rwXxP02Y2C_zVU.100u0___J0q0rwxx|40606psv4A0f0v__30oJT_OY.10606psv1A0f0v__30oJT_OY.10606psv1A0f0v__30oJT_OY10221_7-|7000y___10000_3_100F0_I_100U0_X_100j0_m_100y0___.7000y___10000_3_100F0_I_100U0_X_100j0_m_100y0___100003__|4i000___|4G000___|10061__-N0n0ouG_.100A1__-N0n0ouE_|10000x__10x9L_Cg10xUL_Xg10xpL_sg|10000Wv_30RBL_lg107pPS_k.10000lv_30f3A_tr107pPS_k.40000f__30Z18__t|4P000___|4BB00___40007S5u.4B000m__40W37_7u.4B000k__40V47_8u|1C083_hyPLAd7f_uVTN0j0otSy103H7yPu70aawdg_.1C073_dyPg9a7l_uVTN0k0ovPy103F7yMu70aXwdc_|10000z__30x6Q_Bb|101T0_b_70p0qxWy7050qDWyP03X2C_zVS.101L0_Q_40706v3v40R0QbNbP05N7A_uVQ.100P0_V_J0q0rwRxP03S5A_wVS706Rvvg_.100Q0_X_J0q0rwTxP03T4B_xVU706Tvvi_|10000___.30000___|10000_g_104X2x_z|10000x__10wnB_rq|P0ND0n__VU10N3SeTZ1000G_4l.P0ND0m__VT10N3SeTZ1000G_4l.P0ND0q__VZ10N3SeTZ1000G_4l.10ND0o__10N3SeTZ1000G_4l.P0100-__VW|V0PGrcxvVP70KshW-xB000i_N_10Kw4W_x.V0NGpexuVW70Qshc-vB000g_Z_10Qw6c_v|40100O5_4000HJ_k309sKx_h40qiK_yh.4000LN5g4030OE_d308jPxsc40qfP_kcA064pKM_10624I6x.4010EO5n4000OJ-d309rPx-c40qfP__cA084pLM_10824J6x|10000x__10x9L_Cg10xUL_Xg10xpL_sg|4x000_W_10IRSj_Z10CsRp-a40m6I-Lj.4x000_S_10IRSj_Z10CsRp-a40m6I-Lj|48000___.480F0-__40307XOu30kOG_al.480M0___40307YOu.48000-__30kBG_Sl|4m000___.4t000___|10900pN_1Z0JKyxhPA7vNr_eVL|40909s7s40S3SZ-Z4L0n0___.40000_6_40P3Pcpc4L2T2z_z|10I00_4_P0A10D__VL.10D00_4_P0810B__VN.10400_4_P03107__VS|10000z__30wXB_xq30w4B_Uq|400c0___10O0Pdec.400D0___10F0HmGk.400e0___10O0Pdgc.100Q0___10K0LhSg|40000_6_40P3Pcuc409b9s_s.4T000___|10000w__10v9p_ss|H0j0M_bfH0j0M_bf40DADjlo103eEgpnP0iEPn-cVO30PTIinj10EEInNj10dx0g__408PCUjp|49000i__10adT-iY10aJT-OY10xKS_hZ.4o000k__10cgT_lY10cGT_LY10xIS_jZ.4o000o__10gmT_rY10gAT_FY10wCS-pZ.4o000l__10djT_oY10dDT_IY10xFS_mZ|10060a__10SQ1_Z-J0u0uyVy10VY3wcy|1m000___|100h9__sP0500Ll_VZ10JXQaab10XYRaha30Fa9lts|4J000___.4q000___|10000_V_105U4d_x.10000_a_104Z4i_x.10000_k_104i4t_x|10000v__30u6QxBb10u7G_9l10uFG_Il10uNG_Ql10uWG_Yl10ueG_gl10umG_ol|100PBenq30ccK_nh10O07TTu30Jo0e__10QkLXqg.100X5e_w30cnG__l10N00Uc_|3005Bpwq3Aq5B_wq3Z0078_u2Z2QiHb_2Z2Q0HbJ|108g0tu_N0m0nqdvb0pn3y_yVYD0mGApjr.108X0ti_N0m0nqVvb0pd3y_yVYD0mDApar|10000_R_102I0H__7072s_a_.10000_T_101J0I__7078s_f_.10100_Y_100L0L__708Ks_q_.10000_V_100K0J__707Ms_s_|10000_y_M0axav_v.10000_s_100j06__M0asavvv|100v0___J0r0r-v-.100v0___J0k0kuvu.100v0___J0t0tyvy.100v0___40R1Raxa40C0Cp4p|10000z__30x6Q_Bb|4Z303yoy4s5n5w_w40000_8_.1Z303yoy1s5n5w_w10000_8_|10061__-N0n0ouG_10172-Ez.10071__-N0n0ouF_10192-Gz|Pe000zb_VX10AY0ep_10HpGU_l.Pe000zK_VX10CJ0cS_10SMTU_Y|10000x__30w8A_nr10wo2zwz'.split('|')[c].split('.'),[V,F]=loft(L[u*L.length|0])
return [V.map(p=>p.map((x,j)=>a[j]/Math.max(...a)*(x+b[j]*(.5-Math.abs(x))*(j==2?2*x:1)))),F]
}
