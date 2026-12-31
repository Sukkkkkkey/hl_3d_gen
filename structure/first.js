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
let [a,b,u]=scale(c,s),L='3S06S_UZQcMDYhM_PV103MWDRjQFMD0hMTbV103MIDRWPc0FUC_XVS90T0fgHj.3S02S_YZQFKD0ZIWbV90T0KbHOQsKDVZI_PVPc2KVA_WVS.3S14T_YYQFND0ZJWaV703PKATW90T0KbJOQsNDVZJ_QVPc0NUC_XVS|4D000___.17000___.19202zyz400v0___.47000___.4j000___|1j200_m_400DDEao70SQhb_l10SyGb_l.4j000_d_70RQha_l.10000_d_70SaBZ_E10SwBZzq|4J000___.P7400x__VZ.1D000___10Ux2X_z.17000___|17000___.19000___.49000___|100A1_R-101024_zJ03238K710x20-e_425S6Lav.100A2_Rz100024_zJ03327K7100i0_o_70u53yr7425S6Kav400o0_v_.100A2_Rz100024_zJ03327K7100D0_t_70u53yr7425S6Kav.100B0_d_100005__J0t0tzLz|100v0___J02017-5.100N0_V_P03a28_zVS706P5BrA70502AU670t02xU6.103U0_b_P03i28_zVS706Q6BwB70603AY770u03yY7709Z3sp9.103T0_a_P03k08__VS706P6ByA70u02yV7|10606psv1A0f0v__30oJT_OY10221_7-.40606pRv4A0f0v__30oJT_OY106R6psv.10207qOu30mGR_Ja1A0i0t__30pOPsdc402O7qmu|A0002__410121-4-101G0-I_103U1yX-101j2-lz102x1zz-.7000y___10000_3_100F0_I_100U0_X_400j0_m_100y0___100003__|4i000___.4O000___.4K000___|4G000___.4q000___.4G000___.4n000___|N0804IQD1C050___.100A1__-N0n0ouE_.1w081__-N0n0ouF_.N0804IQD10050___|10000y__10vfJ_li.70021xz310202v3z102U0vX_100y1x_-101514w-10v23yzy10wFP_Ic|1r000gv_10DpMU_f3Qc4L_ov.10000Wv_30RBL_lg107pPS_k.1r000gy_10DnLU_g.40000bv_30W9I_nj.1r000gv_30Z18__t|4P000___.4u000___.4b000___.4j000___|43000l__40d28_4t40l2Fz5m.4BB00___40007S5u.S6200j__VX40b01_5-4lX00_3_.43000l__40d28_4t40l2Fz5m40V47_8u.4BG00___40b36_7v40l4Fy7m|B0700ISAB0l00wSA14291_c-1R0N3n_y.1C083_hyPLAd7f_uVTN0j0otSy103H7yPu70aawdg_.4C073_eyPgAb7j_uVTN0k0ouQy103G7yNu70aYwdd_|10000y__.0h000___.0l000___|103T0_a_P03k08__VS706P6ByA70602AV770u02yV7.107I0_b_P02c0G__VT70AM6FuA709G0zo910701_L-.100O0_V_70202ARA70r02yRAP03R0A__VU.S04N0-W_VUV0A04ER8VTV0u04yR8VTP05R0B__VQV0CU3qh9VU|30000y__.00000y__10vWV_vW|10000_g_104X2x_z.1t000_g_104X2x_z.104X2x_zD04j3D_yD0Gj3P_y10Rj3a_y|10000x__10wnB_rq.1C000y__10wkA_pr|10YD0j__10P0ScSZ4000J_4i.P0100-__VW.10YD0j__10N3SeTZ1000G_4l.S0ND0m__VT10N3SeTZ1000G_4l|52000_ME70OG1dn5V0Ok8d-CcV5200n_M_10OxEd_n20Tk4Ym9.52000_PL70OG6do9V0OjBd_EbV5200g_P_10NxFe_m20Tk8YmC.52000_NM70OE6dp9V0PjBc_FbV5200f_N_10PxFc_m70PF9cnC|4000EL_n304VN_ge40sML_dg506P0FX_.4000IN5j4R10OG_d308oPxxc40qeP_ucA064pKM_10624I6x.4010EO5n4i00OJ-d309rPx-c40qfP__cA084pLM_10824J6x|10000x__10xUL_Xg10xpL_sg|S1100xH_VXS14B3-TyVXP0NHSqwZVbP0QvMz_fVW.45000_P_10QORqya.4x000_S_10IRSj_Z40m6I-Lj|43031u_-42Z84_PxB0A00aY7.480M0___40307YOu.Sy200___VPS0cV6-ivVU.Sd000v__VPS0bA6yNvVU.43060___B0B02ec8|4H000___.4w000___.4m000___.4t000___|P240KzdhVRS0Kc0c__VR.10900pN_PE8OJ__iVd.12900kT_PE0RSv_ZVP|4090As6r40P1Qcsb4g0i0___.40000_6_40O3Odrd4LAWAr_r.S0U3PXscVT40I0Jh6iSg1X0___VW|10I00_4_P0A10D__VL.P05208__VT10000_4_.10E00_4_P0810B__VN00A2TF4Y.10B00_4_S0610A__VP|10000y__|P04E0w__VRV0B02ITAVSV0r02yTAVS.10P0Ocjd300a0W-_10Znve-z10avvn_z00Wa0_-_.300a0_-_10Znve-z10avvn_z.4E0e0___10O0Pdgc|4T000___.40000_6_40P3Pcuc4H9b9s_s.S0S3NavfVM40M0Kj7h410c0___S0N0IenjVk|10000z__10vSJ_Zi.1Q000z__10wjJ_mi.10000w__40v9p_ss|H0j0K_bhH0j0K_bh40CADklo103eEgpnP0iEPn-cVO30PTIinj10EEInMj10dx0g__407PCUjp.H000MKVf4HEDFibm30PUIioj404ZHWfk10ADNUIeP0lBRp_aVR10gu0kx_|49000i__10adT-iY10aJT-OY10xKS_hZ.4o000o__10gmT_rY10gAT_FY10wCS-pZ.4o000k__10cgT_lY10cGT_LY.4o000k__10cgT_lY10xIS_jZ|106O0-T_V0904CR8VWV0s04wR8VW10000N__10400l__70ET3sg9.10060a__10SQ1_Z-M0u0uyVy10VY3wcy.107T0-b_V0904DX9VWV0r04vX9VWP0100N__VWP07S3-lyVW10Vd3why|4f000___.1f000___.1m000___.1X000___|100h5__wP0500Ll_VZ10JXQaab10XYRaha3QFa9lts.30IhB_yqP0500Ll_VZ10JXQaab10XYRaha30Fa9lts|4D000___.1D000___.4q000___40U0UXzXG16oJV_i|10700od_P04E77_uVR10g5B_9q.P0300hd_VT10U7D_AoP04V99_sVR105a6agv.P0200qw_VX10iAD_Fo10At6n_v.10100nn_100b0i__.1u000_V_105U4d_x|10000v__30u6QxBb10u7G_9l10uNG_Ql10uWG_Yl10ueG_gl10umG_ol.0Q000w__10r6A_Ar10rF9_Js10qN8_Rt10qW9_as10qf9_js|100PBenq30ccK_nh10O07TTu30Jo0e__10QkLXqg.100X5e_w30cnGo_l10N00Uc_00onG__l|300BGpql1060UB_X106U0BX_.0M0EF_nm1060UB_X106U0BX_.3h0HH_kk103T09Y_.3h055_ww1030T9_Y|108X0ti_N0m0nqVvb0pd3y_yVYD0mDApar.3b3e0yn_N0B02GeBH0CI5Fewb01k85_tVU.0b3e0yn_N0B02GeBH0CI5Few|105I0_d_P02a0F__VT70AK5EvA708I0zo910902xLz.10000_T_101J0I__.10000_U_100J0I__A07Cs_i_|10000yn_10vMJ_RiA09mARoSA0XmApoS103j09__.10000zz_10viA_mrA06w7P_Q.10000yx_10whA_mrA0aw5s_Q|100v0___J0k0kuvu.400u0___40T4TYxY40G0Gl7l.100w0___M03027v7.100r0___J03038z8.100w0___JA3027v7|4r000y__10v9M_Gf.10000zW_30x6Q_Bb400W0z__.0S000___|SW700x__Vc.1Z303yoy1s5n5w_w.4c036_qv.4Z303yoy40000_8_.40609v5s4W025_kw4H1V0-__|N0502GMB1p030_t_10553wFy10mhNs_e.10001_v-704W0wi210Eo9n_sN0801GCB.10061_Y-N0n0ouG_10172-Fz400Y1__-|0X000_Q_10URTX_Y.0X000_U_10CLAchr.Pe000zb_VXP09GDkToVYP0eIVg_WVf|10000y__30tPB_nq.1h000y__30tPB_nq.10000y__30w8A_nr.10000y__3XtNB_qq'.split('|')[c].split('.'),[V,F]=loft(L[u*L.length|0])
return [V.map(p=>p.map((x,j)=>a[j]/Math.max(...a)*(x+b[j]*(.5-Math.abs(x))*(j==2?2*x:1)))),F]
}
