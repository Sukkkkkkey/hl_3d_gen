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
let [a,b,u]=scale(c,s),L='3S14T_YYQFND0ZJWaV703PKATW90T0KbJOQsNDVZJ_QVPc2MV9_WVS.3S14T_YYQFND0ZJWaV90T0KbJOQsNDVZJ_QVPc0NUC_XVS.3k0HR_NaQcMDYhM_PV103MWDRjQFMD0hMTbV103MIDRWPc0OUC_XVS90T0fgHj3k0RR_Va|4D000___.17000___.47000___.4j000___.4J202zyz400v0___|1j200_m_70SSCZ_F10SvDZyo.1j200_c_70SSCZ_F.4j000_d_A0RQha_l10RyGa_l|1D000___.4J000___.1J000___.17000___.10000___|1D000___.17000___.19000___.49000___|100A2_Rz100024_zJ03327K7100i0_o_70u53yr7425S6Kav400o0_v_.100B0_d_100005__J0t0tzLz.10060_D_J0303AKAP03K09y_VS109X6Sgv10r90x__400K0_X_400D0_K_|100N0_V_P03a28_zVS706P5BrA70502AU670t02xU6.103U0_b_P03i28_zVS706Q6BwB70603AY770u03yY7709Z3sp9.103T0_a_P03k08__VS706P6ByA70u02yV7.403T0_a_P03k08__VS706P6ByA7Z602AV770u02yV7.100v0___JP2017-5|40606pRv4A0f0v__30oJT_OY106R6psv.10207qOu30mGR_Ja1A0i0t__30pOPsdc40606psv.10606psv100f0v__30oJT_OY10221_7-.10207qOu30mGR_Ja1A0i0t__30pOPsdc402O7qau102a7qmu|7000y___10000_3_100F0_I_100U0_X_100j0_m_100y0___100003__.A0002__410121-4-101G0-I_103U1yX-401j2-lz102x1zz-|4i000___.4O000___.4K000___.4L000___|4G000___.4q000___.4G000___.4n000___|100A1__-N0n0ouE_.1w081__-N0n0ouF_.N0804IQD10050___.N0804IQD1C040___|10000y__10vfJ_li.70021xz310202v3z102U0vX_100y1x_-101514w-10v23yzy10wFP_Ic.14000x__10x9L_Cg10xUL_Xg10xpL_sg|10000Wv_30RBL_lg107pPS_k.10000c__30X8G_vl.40000f__30Z18__t.1r000gv_10DpMU_f.1r020ct_3Qc4L_ov107pPS_k|4P000___.4u000___.4b000___.4j000___|43000l__40d28_4t40l2Fz5m.4BB00___40007S5u.43000l__40d28_4t10l2Fz5m40V47_8u.4BG00___40W37_7u4lZ00_3_.43000l__40d28_4t40l2Fz5m10V47_8u|B0700ISAB0l00wSA14291_c-1R0N3n_y.B0700ISA80l00wSA14291_c-1R0N3n_y.4C083_hyPLAd7f_uVTN0j0otSy103H7yPu70aawdg_.1C073_dyPg9a7l_uVTN0k0ovPy103F7yMu70aXwdc_100C8_Gt|0h000___.0l000___.10000z__|103T0_a_P03k08__VS706P6ByA70602AV770u02yV7.107I0_b_P02c0G__VT70AM6FuA709G0zo910701_L-.100P0_W_40606v3v40Q0QbTbP03T5B_wVS.100O0_V_70202ARA70r02yRAP03R0A__VU.4Q0O0_V_70202ARA70r02yRAP03R0A__VU70AU3sg9|30000y__.0b000y__10vWV_oW|1t000_g_104X2x_z.10000_g_105a2D_z10Gc0Oz_10bc1ky-10mb2v-z|1C000y__10wkA_pr.1b000x__10wnB_rq.10000x__1TvkB_oq|P0100-__VW.40YD0j__10P0ScSZ1000G_4l.10YD0j__40N3SeTZ1000G_4l.40TG0i__10P1ScSZ4000J_4i|52000_PL70OG6do9V0OjBd_EbV5200g_P_10NxFe_m20Tk8YmC20TkpYmt|10006K_v305fMzof40sWK_nh506F0EL_.4010EO5n4100OJ-d309rPx-c40qfP__cA084pLM_10824J6x503C0CJ_.4010EO5n4i00OJ-d309rPx-c40qdP_vcA084pLM_10824J6x|10000x__10xpL_sg.10000y__10vCJ_Ii|S1100xH_VXS14B3-TyVXP0NHSqwZVbP0QvMz_fVW.45000_Q_P0FFSlxZVU10CsRp-a40m6I-Lj.45000_P_15QORqya|480M0___40307YOu.43060___B0B02ec8.Sy200w__VP30kCG_Sl.Sd000v__VPB0B02ec8.43031u_-42Z84_Px|4m000___.4Y000___.4X000___.4c000___|PN40KzdhVRPE0UQt_bVN.10900pN_PE8OJ__iVd.P040KzdhVRS0Ne0g__VU.10800jV_PE0UQt_bVN|40000_6_40O3Odrd4LAWAr_r.S0M3PetcVWSg1X0___VW.4031Ay6r4gP1Qcsb4L0i0___|P05208__VT10000_4_.10C00_4_S0820B__VN.1iE00_4_P0810B__VN00A2TF4Y|10000y__|P04E0w__VRV0B02ITAVSV0r02yTAVS.10P0Ocjd300a0W-_10Znve-z10avvn_z00Wa0_-_.300a0_-_10Znve-z10avvn_z.4i0e0___40O0Pdgc|4T000___.40000_6_40P3Pcuc4H9b9s_s.40P3Pcpc4H2T2z_z.4T000___4090Bs6qS0S1JZsiVh|10000z__10vSJ_Zi.1C000w__10v9p_ss.1Q000z__10wjJ_mi.10000w__40v9p_ss.10000z__40wjJ_mi|H000MKVf4HEDFibm30PUIioj404ZHWfk10ADNUIeP0lBRp_aVR10gu0kx_.H0j0M_bfH0j0K_bh40CADklo103eEgpnP0iEPn-cVO30PTIinj10EEInMj10dx0g__407PCUjp|4o000o__10gmT_rY10gAT_FY10wCS-pZ.4o000k__10xFT_mY10ciS_nZ.4o000k__40cgT_lY10cGT_LY.49000i__10diT_nY10dET_JY10xGS_lZ|106O0-T_V0s04wR8VW10000N__106S3_ly70ET3sg9.10400l__10SQ1_Z-J0u0uyVy10VY3wcy.10060aY_10SQ1_Z-J0u0uyVy10VY3wcy400Y0am_100m0a__|4f000___.1f000___.1m000___.1X000___|30IhB_yqP0500Ll_VZ10JXQaab10XYRaha30Fa9lts.100h5__wP0500Ll_VZ10JXQaab10XYRaha3QFa9lts10DQPTWc.S2200Hk_VZ100e9__s30HfB__q10DROTWd10QROThd|4D000___.1D000___40U0UXzX.49000___S1MoJg_iVX|P0300hd_VT10U7D_AoP04V99_sVR105a6agv.40100nn_P0400lw_VR10f6A_Cr.10000_c_10200pp_10f6A_Cr|10000vW_30u6QxBb10u7G_9l10uNG_Ql10uWG_Yl10ueG_gl10umG_ol400W0v__.1r000y__10v2J_8i10vBJ_Hi10vKJ_Qi10vkJ_qi10vtJ_zi|400X5e_w30cnG__l10N00Uc_.100PBenq00ccK_nh10N07UTu30Jo0e__10QkLXqg.30NX1mp-30cnG__l10N00Uc_10QkLXqg.100PBenq30ccK_nh10O07TTu30Jo0e__|300BGpql1060UB_X106U0BX_.3h0HH_kk103T09Y_.3h055_ww1030T9_Y.0M0EF_nm4060UB_X106U0BX_|3b3e0yn_N0B02GeBH0CI5Fewb01k85_tVUH0EF3HYy.3b2f0zo_N0B03GeCH0BH8Get.108X0ti_O00i08s_MVO0ti0_s_eVH0EK3HbyN0B00LgD|101F0_Y_70C04GO970n04rO9P01O0Q__VU10HU6ycV10HUWydv704O3yo9.107I0_b_P02c0G__VT70AM6FuA709G0zo910701_A-407A1_L-.10000_U_100J0I__.1l000_U_100J0If_707Cs_i_400f0I__|10000yp_10vNJ_SiA09oARqSA0XoApqS103o09__.10000zz_10viA_mr.10000yx_1pwhA_mrA06w5O_Q|100v0___J0k0kuvu.400u0___40T4TYxY40G0Gl7l.1b0w0___JA3027v7.100v0___M03027v7.100r0___M0t0tyvy|0S000___.44000z__30x6Q_Bb.10000zW_400W0z__|4H609v5s4c025_kwSI300y__VS.1Z303yoy.40003_ly4H7S0u__.4H609v5s4c025_kw4c227zpu|1p050___10555wIw.10011_T-10Hp9k_sN0701GCB400T1_v-.10061_Y-N0n0ouG_10172-Ez704Y0wk2400Y1__-|0X000_Q_10URTX_Y.0X000_U_10CLAchr.Pe000zb_VXP09GDkToVYP0eIVg_WVf.Pe000zb_VXP09GDkToVYP0eIVg_WVf10DY0bp_|10000y__30tPB_nq.1h000y__30tPB_nq.1P000y__30tPB_nq.10000y__3VtPB_nq'.split('|')[c].split('.'),[V,F]=loft(L[u*L.length|0])
return [V.map(p=>p.map((x,j)=>a[j]/Math.max(...a)*(x+b[j]*(.5-Math.abs(x))*(j==2?2*x:1)))),F]
}
