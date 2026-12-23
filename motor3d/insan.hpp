#pragma once
#include "hayvan.hpp"
// AİLE: Anne, Baba İbrahim, Ada, Uras (3B). Onaylı 2B çizimlere (assets/sprites/kaynak) benzetilir: saç, kıyafet, renk ve boy oranı aynıdır.
// Model adları: anne3 baba3 ada3 uras3; mevsim eki: ada3_bahar (ev içi, ilkbahar, sonbahar), ada3_kis (kışın dışarısı). Yerel eksen: +Z ön, +Y yukarı. Kare kaynaştırma (film.hpp) için köşe sayısı harekete göre DEĞİŞMEZ.
struct Kisi{string ad;int mev=0;bool kiz=0,cocuk=0;   // mev: 0 yazlık (asıl kıyafet), 1 bahar/ev (uzun kol, uzun paça), 2 kış (ayrıca bere, atkı, bot)
 V ten,sac,kas,iris;
 float kalca=1.f,omuz=.60f,kafa=1.12f;          // kalça yüksekliği; omuz ve kafa merkezi kalçaya göre
 float omuzX=.235f,kol=.70f,kolR=.052f,bacX=.105f;V K={.40f,.44f,.39f};float goz=.86f;float el=1;};
// Kafa yüzeyi: tepe yuvarlak, çeneye doğru daralır. Yüz parçaları aynı denklemle oturur.
inline float YONI=1.02f;   // modelin duruş yönü (önizlemede ON=0 ile önden bakılır)
inline float cene(float t){return 1-.07f*s(-.10f,-.95f,t);}
inline float yari(float t){return t<0?powf(max(0.f,1-powf(-t,2.7f)),.50f):sqrtf(max(0.f,1-t*t));}
inline float yanak(float t){return 1+.035f*bell((t+.30f)/.32f);}
V kafaN(V K,float a,float t){float c=yari(t);return {K.x*c*cene(t)*yanak(t)*sinf(a),K.y*t,K.z*c*(1-.10f*s(0,-1,t))*cosf(a)};}
float kafaZ(V K,float x,float y){float t=y/K.y,c=max(.01f,yari(t)),w=K.x*c*cene(t)*yanak(t);return K.z*c*(1-.10f*s(0,-1,t))*sqrtf(max(.02f,1-sq(x/w)));}
// İki kemikli eklem: dirsek/diz yeri
V eklem(V A,V&T,float l1,float l2,V yon){V d=T-A;float L=len(d),m=(l1+l2)*.995f;if(L>m){T=A+d*(m/L);d=T-A;L=m;}V u=norm(d);float a=(l1*l1-l2*l2+L*L)/(2*max(.01f,L)),h=sqrtf(max(0.f,l1*l1-a*a));V n=yon-u*dot(yon,u);n=norm(n);return A+u*a+n*h;}
V kivrim(V a,V e,V t,float u){V p=u<.5f?mix(a,e,u*2):mix(e,t,u*2-1),q=bez(a,e,t,u);return mix(p,q,.55f*bell((u-.5f)*3.2f));}
template<class R>void uzuv(Stage&d,Space r,int mat,V a,V e,V t,float u0,float u1,V c,R yari,int seg=26){d.loft(mat,seg,20,[&](float u){float w=mix(u0,u1,u);return Vertex{r(kivrim(a,e,t,w)),c,gray(yari(w))};});}
// Saç tutamı: noktalardan geçen yumuşak yassı şerit, ucu sivri
void tutam(Stage&d,Space h,const vector<V>&P,V dis,float w,float kal,V c,float uc=.05f,float bas=.55f,int seg=22){int n=P.size()-1;
 d.loft(SAC_,seg,14,[&](float u){float x=u*n;int i=min(n-1,int(x));V p=spline(P[max(0,i-1)],P[i],P[i+1],P[min(n,i+2)],x-i);float g=mix(bas,1.f,s(0,.35f,u))*mix(1.f,uc,powf(s(.55f,1.f,u),1.5f))*sqrtf(max(.0004f,1-powf(u,14.f)));return Vertex{h(p),c,{w*g,kal*mix(1.f,.45f,u)*max(g,.02f),0}};},h.B*norm(dis));}
// Saç başlığı: kafayı saran, hafif tel dokulu kabuk; th(a) = alın/ense çizgisi (tepeden açı)
template<class F>void baslik(Stage&d,Space h,V K,V c,float kab,F th){
 d.grid(SAC_,150,44,[&](float u,float v){float a=tau*u,A=u>.5f?a-tau:a,T=th(A),q=min(1.f,v/.95f),t=max(.0008f,q*T),k=v>.95f?mix(1.f,-.25f,(v-.95f)/.05f):1.f;
  V p=kafaN(K,A,cosf(t));float tel=.010f*sinf(A*34+3*sinf(t*2.2f))*s(.1f,.7f,t)+.007f*sinf(A*71+t*3)*s(.2f,.8f,t);float e=kab*(1-.55f*s(.72f,1.f,q))*k+tel*k;V n=norm(bol(p,K*K));
  return Vertex{h(p+n*e),c*(1+.10f*sinf(A*23+2*sinf(t*3))),{A*K.x*.8f,0,t*.5f}};},true);}
void el(Stage&d,Space r,V p,V yon,V avuc,float k,V c,int j,float kapa,int seed){
 yon=norm(yon);V z=norm(avuc-yon*dot(avuc,yon));V x=cross(yon,z);Space h={r(p),r.B*M{x,yon,z}};
 pat(d,h.child({0,.055f*k,0}),V{.056f,.072f,.034f}*k,c,1,0,22,.9f,TEN_);
 for(int i=0;i<4;i++){float f=(i-1.5f),L=(.082f-.010f*fabsf(f-.4f))*k;V a={f*.026f*k,.105f*k,0};d.loft(TEN_,8,10,[&](float u){float b=u*(.35f+1.7f*kapa);return Vertex{h(a+V{f*.012f*k*u*(1-kapa),L*(kapa>.01f||1?sinf(b)/max(.01f,b/u*1.f):1),L*(1-cosf(b))*.8f}),c,gray((.0178f-.003f*u*u)*k*sqrtf(max(.0005f,1-powf(u,7.f))))};});}
 d.loft(TEN_,8,10,[&](float u){return Vertex{h(V{-j*(.038f+.045f*u*(1-.5f*kapa)),.040f+.065f*u,.012f+.03f*u*(1+kapa)}*k),c,gray((.019f-.004f*u*u)*k*sqrtf(max(.0005f,1-powf(u,7.f))))};});}
// Ağız: gülümseme, üst dişler, dil
void agizI(Stage&d,Space h,V K,float w,float y0,float dep,float eg){dep=max(dep,.004f);
 auto P=[&](float x,float y,float o){return h(x,y,kafaZ(K,x,y)+o);};auto ust=[&](float a){return y0+eg*a*a;};auto alt=[&](float a){return ust(a)-dep*powf(max(0.f,1-a*a),.50f)*(1-.12f*a*a);};
 d.grid(CLOTH,30,12,[&](float u,float v){float a=2*u-1,x=w*a,y=mix(ust(a),alt(a),v);return Vertex{P(x,y,.007f),mouthc*.92f,{x,y,0}};});
 float dl=sat(dep/.10f);d.grid(CLOTH,20,8,[&](float u,float v){float a=(2*u-1)*.62f,x=w*a,b=alt(a),y=mix(b+dep*.40f*sqrtf(max(0.f,1-sq(a/.63f))),b+.004f,v);return Vertex{P(x,y,.010f*dl+.004f),tongue,{x,y,0}};});
 d.grid(PANE,26,6,[&](float u,float v){float a=(2*u-1)*.86f,x=w*a,y=ust(a)-min(.040f,dep*.36f)*v*sqrtf(max(0.f,1-sq(a/.88f)));return Vertex{P(x,y,.011f*dl+.003f),wht,{x,y,0}};});
 d.tube(CLOTH,26,8,[&](float u){float a=(2*u-1)*1.05f,x=w*a,y=ust(a);return P(x,y,.008f);},rgb(0x7c2f2a),.0085f);
 d.tube(CLOTH,26,8,[&](float u){float a=(2*u-1),x=w*a,y=alt(a);return P(x,y,.008f);},rgb(0xc4564e),.0075f);}
void kisiYuz(Stage&d,Space h,const Kisi&P,const Act&a){V K=P.K;bool kap=gozKapali(a,0,0);float gx=K.x*.395f,gy=-.035f,k=P.goz;
 for(int j:{-1,1}){Space e=h.child({gx*j,gy,kafaZ(K,gx,gy)-.012f},ry(j*.40f)*M{X,Y,Z*.50f});IRISK=1.07f;goz(d,e,k,j,a,P.iris,kap);IRISK=1;
  // üst kapak çizgisi ve kirpikler: kapakla birlikte iner
  float ac=kap?.03f:1-.92f*a.blink;Space g=e.child({0,-.03f*(1-ac)*k,kap?-.10f*k:.004f},M{X,Y*ac,Z});
  d.loft(CLOTH,18,8,[&](float u){float q=pi*(.06f+.88f*u);return Vertex{g(-j*.134f*k*cosf(q),.162f*k*sinf(q),.036f*k),rgb(0x3a1d18),gray((P.kiz?.017f:.012f)*k*(.45f+.55f*sinf(pi*min(1.f,u*.75f+.2f))))};});
  if(P.kiz)for(int i=0;i<3;i++){float q=.40f+.30f*i;V b={j*.134f*k*cosf(q),.162f*k*sinf(q),.030f*k};d.loft(CLOTH,8,8,[&](float u){return Vertex{g(b+V{j*.052f*u*cosf(q*.6f),.030f*u+.020f*u*u,.006f*u}*k),rgb(0x3a1d18),gray(.011f*k*(1-.85f*u))};});}
  float ic=a.sad?.05f:0,yk=(a.joy?.035f*a.hop:0)+(a.talk?.016f*a.jest:0);
  d.loft(CLOTH,16,10,[&](float u){float x=(gx-.085f*P.goz+.19f*P.goz*u),y=gy+.225f*k+.035f*sinf(pi*(.15f+.75f*u))+yk+ic*(1-2*u);float w=(P.kiz?.014f:.021f)*(.45f+.75f*sinf(pi*min(1.f,.18f+.72f*u)))*(1-.55f*u*u);return Vertex{h(x*j,y,kafaZ(K,x,y)+.006f),P.kas,{w,w*.6f,0}};},Z);
  float yx=K.x*.66f,yy=-K.y*.36f;d.grid(CLOTH,24,6,[&](float u,float v){float x=yx+.085f*v*cosf(tau*u),y=yy+.056f*v*sinf(tau*u);return Vertex{h(x*j,y,kafaZ(K,x,y)+.0035f*(1-v*v)+.0006f),mix(rgb(0xff9a8c),P.ten,.40f+.60f*s(0,1,v)),{x,y,0}};},true);
  // kulak
  Space ku=h.child({K.x*.985f*j,-.035f,-.03f},rz(-j*.10f)*ry(j*.35f));pat(d,ku,{.040f,.092f,.066f},P.ten,4,0,24,1,TEN_);pat(d,ku.child({.020f*j,.002f,.016f}),{.026f,.058f,.038f},P.ten*V{.93f,.80f,.76f},4,0,18,1,TEN_);}
 pat(d,h.child({0,-K.y*.235f,kafaZ(K,0,-K.y*.235f)+.012f},rx(-.1f)),{.038f,.032f,.040f},P.ten*V{1.0f,.95f,.93f},4,0,24,1,TEN_);
 float ac=agizAcik(a),e=a.sad?-.045f:.060f;if(a.idle||a.walk)ac=.075f;agizI(d,h,K,K.x*(a.sad?.22f:.31f),-K.y*(a.sad?.62f:.50f),a.sad||a.sleep?0:ac*.74f+.012f,e);}
void insan(Stage&d,const Kisi&P,const Act&a){
 auto C=[](unsigned x){return rgb(x);};bool anne=P.ad=="anne3",baba=P.ad=="baba3",ada=P.ad=="ada3",uras=P.ad=="uras3";float ph=a.ph,O=OTUR;bool uzun=P.mev>0,kis=P.mev==2;
 V BR=uras?C(0xe8323c):ada?C(0x9a5be0):anne?C(0xffb52e):C(0x2fa35a),BR2=C(0xfffaf2),PC=uras?C(0x2b4c80):ada?C(0x7d4cc4):C(0x3a4a78),BT=uras?C(0x8a5230):ada?C(0xc7569a):C(0x7a4a2c);   // bere-atkı, ponpon, paça, bot
 float n1=.012f*sinf(ph),by=OTUR?.155f:P.kalca*(1-.15f*a.sq+.025f*fabsf(a.st)+(a.walk?-.012f:a.run?-.07f:0));
 float one=a.run?.20f:a.joy?-.10f*a.hop:a.sad?.10f:a.walk?.045f:a.talk?.02f*sinf(ph):0;
 Space r={{0,a.bob*.8f+(OTUR?.05f:FILM?.42f:.36f)*a.hop,0},ry(YONI)};
 Space G=r.child({(a.walk?.018f*sinf(ph):a.idle?.010f*sinf(ph):0),by,0},rz(a.walk?.035f*sinf(ph):a.talk?.022f*sinf(ph):a.idle?.012f*sinf(ph):0)*ry(a.walk||a.run?.12f*sinf(ph):-.20f*(1-O)));
 Space T=G.child({0,.04f,0},rx(one));auto Gi=[&](V w){return G.B.inv(w-G.p);};(void)Gi;   // T: gövde
 float SX=P.omuzX,OY=P.omuz-.04f;V cl=anne?C(0x25c0c8):baba?C(0xfbfbf8):ada?C(0xff7fb2):C(0x1f8ff0);float cd=P.cocuk?.86f:1;
 // ---- bacaklar ----
 float L=P.kalca-.085f,l1=L*.52f,l2=L*.50f;
 for(int j:{-1,1}){float p=ph+(j>0?0:pi),sw=a.walk?.42f*sinf(p):a.run?(P.kiz?.55f:.80f)*sinf(p):0,li=(a.walk?.10f:a.run?(P.kiz?.13f:.26f):0)*max(0.f,cosf(p));
  V H=r.B.inv(G(P.bacX*j,-.02f,0)-r.p),F={(P.bacX+.012f)*j,.085f+li,sinf(sw)*L*.72f-.015f};
  if(a.joy){F.y+=a.hop*(j>0?.20f:.10f);F.z-=a.hop*(j>0?.20f:.05f);F.x*=1+.3f*a.hop;}
  if(OTUR){float sl=.04f*sinf(ph+j);F=P.cocuk?V{(P.bacX+.03f)*j,.10f+sl+.06f*a.hop,L*.93f}:V{(P.bacX+.04f)*j,.02f,L*.86f};}
  V D=eklem(H,F,l1,l2,OTUR?V{0,1,.2f}:V{.10f*j,0,1});float ayk=OTUR?-.95f:a.walk||a.run?.60f*max(0.f,cosf(p))*(sw<.1f?1:-.5f)+.28f*max(0.f,sw)*-1.f:a.joy?.7f*a.hop:0;
  if(baba){uzuv(d,r,CLOTH,H,D,F,0,.97f,C(0x3f7fb8),[](float u){return .122f-.034f*u;});V t=norm(F-D);Space c={r(F-t*.045f),r.B*up(-t,Z)};turn(d,CLOTH,c,C(0x9cc6e6),{{-.035f,.092f,.092f},{-.030f,.104f,.104f},{.035f,.104f,.104f},{.045f,.090f,.090f}},26,10);}
  else{float R0=anne?.088f:.080f,R1=anne?.046f:.052f;uzuv(d,r,TEN_,H,D,F,0,1,P.ten,[&](float u){return mix(R0,R1,s(0,1,u))+.012f*bell((u-.68f)*6);});
   if(uras){uzuv(d,r,CLOTH,H,D,F,0,.50f,C(0x2b4c80),[](float u){return .112f+.018f*u;});V t=norm(kivrim(H,D,F,.50f)-kivrim(H,D,F,.42f));Space c={r(kivrim(H,D,F,.49f)),r.B*up(-t,Z)};turn(d,CLOTH,c,C(0x3d659c),{{-.034f,.108f,.108f},{-.030f,.130f,.130f},{.030f,.130f,.130f},{.038f,.112f,.112f}},26,10);}
   if(uzun)uzuv(d,r,CLOTH,H,D,F,uras?.40f:0.f,.96f,PC,[&](float u){return (uras?.104f:anne?.098f:.088f)-(uras?.022f:anne?.034f:.022f)*u;});
   if(!anne&&!uzun)uzuv(d,r,CLOTH,H,D,F,.80f,1,C(0xfdfdfd),[](float u){return .060f+.010f*bell((u-.81f)*40);},14);}
  // ayakkabı
  if(kis){float R=baba?.112f:anne?.094f:.090f;V t=norm(F-D);uzuv(d,r,CLOTH,H,D,F,.80f,1.f,BT,[&](float u){return R;},24);V q=kivrim(H,D,F,.81f);Space c={r(q),r.B*up(-t,Z)};for(int i=0;i<12;i++){float w=tau*i/12;pat(d,c.child({R*.98f*cosf(w),0,R*.98f*sinf(w)}),gray(.034f),BR2,1,0,10,1);}}
  Space S=r.child(F,ry(.16f*j)*rx(ayk));V sc=anne?C(0x25c0c8):baba?C(0xf6f6f4):ada?C(0xf2609a):C(0x1f86ea);if(kis)sc=BT;float ks=P.cocuk?.98f:1.06f;
  if((anne||ada)&&!kis){pat(d,S.child({0,-.035f,.055f}),V{.070f,.050f,.150f}*ks,sc,2,0,34,.9f,PANE);pat(d,S.child({0,.002f,.028f}),V{.052f,.030f,.082f}*ks,anne?P.ten:C(0xfdfdfd),2,0,26,1,anne?TEN_:CLOTH);if(ada){d.tube(PANE,16,8,[&](float u){float q=pi*u;return S(.064f*cosf(q),-.030f+.066f*sinf(q),.055f);},sc,.014f);}
   kutu(d,S.child({0,-.074f,.050f}),V{.062f,.012f,.142f}*ks,sc*.72f,.5f,CLOTH,22);}
  else{pat(d,S.child({0,-.018f,.050f}),V{.084f,.068f,.160f}*ks,sc,2,0,36,.88f);pat(d,S.child({0,.032f,-.030f}),V{.074f,.058f,.080f}*ks,sc,2,0,28,.9f);if(uras)pat(d,S.child({0,-.030f,.145f}),V{.076f,.050f,.080f}*ks,C(0xfdfdfd),2,0,28,.9f);
   kutu(d,S.child({0,-.070f,.052f}),V{.088f,.017f,.166f}*ks,C(0xfdfdfd)*(baba?.90f:1),.55f,CLOTH,30);for(int i=0;i<3;i++)d.tube(CLOTH,10,8,[&](float u){float x=(u-.5f)*.085f;return S(x,.046f-.010f*i+.010f*sinf(pi*u),.060f+.030f*i);},uras?C(0xfdfdfd):C(0xd9dce2),.009f);}}
 // ---- gövde ----
 float N=1+n1;auto g=[&](vector<Sec> k,V c,float sh=.92f,int m=CLOTH){for(auto&q:k){q.w*=N;q.d*=N;}turn(d,m,T,c,k,44,26,sh);};
 if(anne)g({{.10f,.170f,.135f},{.16f,.172f,.138f},{.27f,.200f,.162f},{.38f,.232f,.196f,.012f},{.47f,.238f,.178f,.004f},{.53f,.222f,.140f,-.006f},{.545f,.196f,.118f,-.008f}},cl);
 if(baba)g({{-.12f,.210f,.150f},{-.11f,.238f,.194f},{.04f,.228f,.182f},{.25f,.230f,.172f},{.42f,.262f,.182f},{.54f,.258f,.160f},{.605f,.170f,.120f},{.640f,.088f,.082f}},cl);
 if(ada)g({{.06f,.150f,.125f},{.12f,.152f,.128f},{.21f,.172f,.142f},{.31f,.186f,.146f},{.385f,.168f,.122f},{.425f,.100f,.090f},{.440f,.070f,.068f}},cl);
 if(uras)g({{-.12f,.180f,.140f},{-.11f,.204f,.162f},{.03f,.196f,.156f},{.18f,.196f,.154f},{.31f,.206f,.154f},{.40f,.182f,.130f},{.450f,.102f,.092f},{.462f,.080f,.078f}},cl);
 if(anne){turn(d,TEN_,T,P.ten,{{.46f,.205f,.142f,.006f},{.54f,.200f,.122f,-.004f},{.59f,.155f,.095f,-.01f},{.63f,.088f,.080f,-.012f},{.70f,.070f,.068f,-.010f},{.80f,.070f,.068f,-.005f}},36,22);}
 else boru(d,T,{0,P.omuz-.12f,-.01f},{0,P.kafa-P.K.y*.72f,-.005f},P.cocuk?.062f:.080f,P.ten,-1,TEN_);
 if(baba||uras){V kc=baba?C(0x3f7fb8):C(0x2b4c80);pat(d,G.child({0,-.035f,0}),V{baba?.200f:.186f,.115f,baba?.152f:.146f},kc,3,0,34,.9f);}
 auto on=[&](float x,float y,float w,float dd,float z0=0){return z0+dd*sqrtf(max(.02f,1-sq(x/w)));};
 // etek (otururken kucağa kıvrılır)
 if(anne||ada){float y0=anne?.14f:.10f,w0=anne?.176f:.155f,d0=anne?.142f:.130f,EL=anne?.66f:.46f,w1=anne?.52f:.42f;vector<V> M0(41);vector<float> B(41);V c={0,y0,0};for(int i=0;i<=40;i++){float v=i/40.f;B[i]=OTUR?pi*.50f*s(.02f,.34f,v)-.45f*s(.72f,1.f,v):0;M0[i]=c;c+=V{0,-cosf(B[i]),sinf(B[i])}*(EL/40)*(OTUR?.92f:1);}
  float sx=(a.walk?.05f*sinf(ph-.6f):a.idle?.012f*sinf(ph-.5f):a.talk?.02f*sinf(ph-.5f):0),sz=a.walk?.035f*cosf(ph*2):a.run?-.10f:0,ac=a.joy?.16f*a.hop+.06f*hiz(a.k-.05f):0;
  auto et=[&](float ic){return [&,ic](float u,float v){int i=min(40,int(v*40+.5f));float q=tau*u,f=powf(v,.62f),pl=(.050f*cosf(q*9+.4f)+.018f*cosf(q*17))*s(.05f,.8f,v);float w=mix(w0,OTUR?w1*.62f:w1*(1+ac),f)*(1+pl)*ic,e=mix(d0,OTUR?.175f:w1*.88f*(1+ac),f)*(1+pl)*ic;V n={0,sinf(B[i]),cosf(B[i])};if(a.run&&!OTUR)e*=1+.42f*v*sat(cosf(q)+.3f);
   V p=M0[i]+X*(w*sinf(q)+sx*v*v)+n*(e*cosf(q))+Z*(sz*v*v)+Y*(ac*.35f*v*v);return Vertex{G(p),(v>.955f?cl*.90f:cl*(1+.05f*cosf(q*9+.4f)*v))*(ic<1?.70f:1),{q*.2f,v,0}};};};
  d.grid(CLOTH,144,40,et(1.f),true);d.grid(CLOTH,60,20,et(.965f),true);
  V kb=anne?C(0x1ba6b4):C(0xf0508f);turn(d,CLOTH,T,kb,{{y0-.045f,w0*1.05f,d0*1.05f},{y0-.040f,w0*1.09f,d0*1.09f},{y0+.030f,w0*1.09f,d0*1.09f},{y0+.036f,w0*1.05f,d0*1.05f}},44,8);
  if(ada){for(int j:{-1,1}){Space b=T.child({.062f*j,y0,d0*1.10f+.018f},rz(.10f*j)*ry(.30f*j));pat(d,b,{.066f,.046f,.026f},kb,2,.01f,24,.9f);d.loft(CLOTH,12,10,[&](float u){return Vertex{T(j*(.012f+.052f*u),y0-.01f-.135f*u,d0*1.12f+.020f+.055f*u),kb,{.012f+.018f*u,.009f,0}};},Z);}pat(d,T.child({0,y0,d0*1.12f+.026f}),gray(.026f),kb*.92f,2,0,18,1);}}
 // süsler
 auto cicek=[&](float x,float y,float z,float R){Space c=T.child({x,y,z},ry(x*1.6f)*rx(-.12f));for(int i=0;i<5;i++){float q=tau*i/5;pat(d,c.child({R*.62f*cosf(q),R*.62f*sinf(q),0}),{R*.46f,R*.46f,R*.22f},C(0xffd23a),1,0,14,1);}pat(d,c.child({0,0,R*.18f}),gray(R*.30f),C(0xf39a1e),1,0,12,1);};
 if(anne){for(int j:{-1,1})cicek(.118f*j,.455f,on(.118f,0,.238f,.190f,.012f)+.006f,.042f);for(int i=0;i<3;i++)pat(d,T.child({0,.425f-.070f*i,.205f-.018f*i}),gray(.012f),C(0xeafcff),1,0,12,1,PANE);}
 if(baba){ // polo yaka ve düğme patı
  for(int j:{-1,1})d.grid(CLOTH,20,8,[&](float u,float v){float q=j*mix(.24f,pi,u);V p={mix(.092f,.158f,v)*sinf(q),.700f-.072f*v-(1-u)*.060f*v,mix(.090f,.172f,v)*cosf(q)-.004f};return Vertex{T(p),C(0xf0f1f2),p};});
  kutu(d,T.child({0,.515f,.166f},rx(-.10f)),{.026f,.085f,.010f},C(0xeceef0),.35f,CLOTH,20);for(int i=0;i<2;i++)pat(d,T.child({0,.545f-.065f*i,.176f+.006f*i}),gray(.011f),C(0xb9bec8),1,0,12,1,PANE);kutu(d,T.child({0,-.100f,.0f}),{.234f,.010f,.174f},C(0xe4e6ea),.8f,CLOTH,30);}
 auto sekil=[&](auto F,float cx,float cy,float w,float dd,V c,float kab){d.grid(CLOTH,60,8,[&](float u,float v){V q=F(u);float x=q.x*v,y=q.y*v;return Vertex{T(cx+x,cy+y,on(x,0,w,dd)+.004f+kab*(1-v*v*v)),c,{x,y,0}};},true);};
 if(uras)sekil([](float u){float q=tau*u,k=fabsf(frac(u*5)-.5f)*2;float R=mix(.046f,.108f,k);return V{R*sinf(q+pi),R*cosf(q+pi)*-1.f,0};},0,.205f,.205f,.156f,C(0xffd52e),.014f);
 if(ada){sekil([](float u){float t=tau*u;return V{.0046f*16*powf(sinf(t),3),.0046f*(13*cosf(t)-5*cosf(2*t)-2*cosf(3*t)-cosf(4*t)),0};},0,.262f,.186f,.146f,C(0xf0355f),.014f);
  for(int j:{-1,1})pat(d,T.child({.052f*j,.412f,.082f},rz(-.35f*j)*rx(-.75f)),{.052f,.034f,.014f},C(0xfdfdfd),1,0,22,.95f);}
 if(uras)d.ring(CLOTH,T({0,.452f,0}),T.B*rx(pi/2),.090f,.012f,cl*.82f,36,8);
 if(kis){float y=P.omuz+(P.cocuk?.030f:.075f),w=P.cocuk?.128f:anne?.150f:.158f,k=P.cocuk?.046f:.052f;V c={0,y,P.cocuk?.004f:-.004f};d.ring(CLOTH,T(c),T.B*rx(pi/2+.10f)*M{X*1.12f,Y,Z},w,k,BR,44,12);d.ring(CLOTH,T(c+V{0,-.050f,.012f}),T.B*rx(pi/2+.16f)*M{X*1.12f,Y,Z},w*1.10f,k,BR*.93f,44,12);
  float sx=-.085f,z0=w*1.10f+k*.6f,L=P.cocuk?.26f:.36f;V kn=T(sx,y-.045f,z0);pat(d,{kn,T.B},V{.060f,.050f,.042f},BR*1.05f,2,0,20,1);float sal=a.walk||a.run?.05f*sinf(ph-.8f):.012f*sinf(ph-.6f);
  d.grid(CLOTH,18,30,[&](float u,float v){float x=(u-.5f)*(.100f+.022f*v),b=.018f*(1-powf(fabsf(2*u-1),4.f));V p={sx-.010f*v+x+sal*v*v,y-.055f-L*v,z0+.020f+.035f*sinf(pi*v*.7f)+b+.03f*a.hop*v};bool bej=(v>.62f&&v<.72f)||(v>.80f&&v<.90f);return Vertex{T(p),bej?BR2:BR,{u*.1f,v*.3f,0}};});}
 // emniyet kemeri (otururken)
 {float gw=anne||baba?.25f:.20f,gd=anne?.215f:baba?.200f:.170f,ys=OY-.04f,yb=.085f;V kay=uras?C(0xff8a2a):C(0x2f6fe8);float k=OTUR?KEMER:0,k1=sat(k/.75f),k2=sat((k-.55f)/.45f);auto yz=[&](float x,float y){return gd*sqrtf(max(.03f,1-sq(x/(gw*1.02f))))+.016f+(anne||ada?.02f*s(.16f,.02f,y):0);};
  V A={gw*.62f,ys,0},B={-gw*.70f,yb,0};auto serit=[&](V p,V q,float Lx,float w){V t=norm(q-p),n=norm(cross(t,Z));d.grid(CLOTH,40,6,[&](float u,float v){V c=mix(p,q,u*Lx)+n*((v-.5f)*w);return Vertex{T(c.x,c.y,yz(c.x,c.y)+.010f*(1-sq(2*v-1))),kay,{u*3,v,0}};},true);};
  float w=k>.01f?1:.004f;
  // omzun üstünden arkaya, koltuğa giden parça: kemer göğüste havada başlamaz (denetçi, 2026-12-24)
  if(k>.01f){V t0=norm(B-A),n0=norm(cross(t0,Z)),p[4]={{A.x,A.y,yz(A.x,A.y)},{A.x*1.02f,P.omuz+.015f,yz(A.x,A.y)*1.02f},{A.x*1.00f,P.omuz+.085f,.02f},{A.x*.98f,P.omuz+.045f,-.20f}};
   d.grid(CLOTH,30,6,[&](float u,float v){float i=1-u;V c=p[0]*(i*i*i)+p[1]*(3*i*i*u)+p[2]*(3*i*u*u)+p[3]*(u*u*u);V n=norm(mix(n0,V{1,0,0}*(n0.x<0?-1.f:1.f),sat(u*1.6f)));V q=c+n*((v-.5f)*.105f);return Vertex{T(q.x,q.y,q.z+.010f*(1-sq(2*v-1))*(1-u)),kay,{u,v,0}};},true);}
  serit(A,B,max(.02f,k1),.105f*w);serit(B,{gw*.80f,yb-.02f,0},max(.02f,k2),k>.55f?.095f:.0005f);V u=mix(A,B,k1);Space tk=T.child({u.x,u.y,yz(u.x,u.y)+.012f});kutu(d,tk,V{.070f,.056f,.022f}*w,C(0xdfe4ee),.35f,PANE,20);kutu(d,tk.child({0,-.003f,.022f}),V{.040f,.030f,.012f}*w,k>=.995f?C(0x35c46c):C(0xee3b45),.4f,PANE,16);}
 // ---- kollar ----
 float kl=P.kol,ku=a.joy?s(.10f,.32f,a.k)*(1-s(.74f,.98f,a.k)):0;
 for(int j:{-1,1}){float p=ph+(j>0?pi:0);V S={SX*j,OY-.045f,-.005f},E={(SX+.085f)*j,OY-kl*.93f,.045f+.010f*sinf(ph)},hin={.55f*j,-.1f,-1};float kapa=.32f;V av={-1.f*j,0,.35f};
  if(a.idle||a.talk){if(uras||(anne&&j<0)){E={(anne?.235f:.235f)*j,anne?.09f:.02f,.075f};hin={1.f*j,-.1f,-.35f};kapa=.75f;av={-1.f*j,0,-.2f};}else if(ada)E={(SX+.21f)*j,OY-kl*.80f,.07f};else E={(SX+.10f)*j,OY-kl*.93f,.08f};}
  if(a.walk||a.run){float q=(a.run?.75f:.40f)*sinf(p);E={(SX+.065f)*j,OY-.04f-kl*(a.run?.62f:.88f)*cosf(q*.8f),kl*sinf(q)*(a.run?.75f:.80f)+(a.run?.16f:.04f)};hin={.3f*j,-.2f,-1};kapa=a.run?.85f:.45f;}
  if(a.talk&&j>0){float q=a.jest;V E2={(SX+.17f)*j,OY-.16f+.07f*sinf(ph*3),kl*.62f};E=mix(E,E2,q);hin=mix(hin,V{.7f*j,-1,-.4f},q);kapa=mix(kapa,.12f,q);av=mix(av,V{-.35f*j,.55f,1.f},q);}
  if(a.ad=="kapak"&&j>0){E={(SX+.34f)*j,OY+kl*.52f,.34f};hin={1.f*j,-.6f,0};kapa=.02f;av={0,0,1};}
  if(a.joy){V E2={(SX+(P.kiz?.36f:.24f)+.03f*sinf(ph*4))*j,OY+kl*(P.kiz?.62f:.76f),P.kiz?.26f:.14f};V E0=E;float q=ku;E=mix(E0,E2,q)+V{j*.22f*sinf(pi*q),0,.10f*sinf(pi*q)};hin=mix(V{.6f*j,-.2f,-1},V{1.f*j,.1f,.15f},q);kapa=mix(.4f,.03f,q);av=mix(av,V{0,0,1},q);}
  if(a.sad)E={(SX+.01f)*j,OY-kl*.97f,.10f};
  if(OTUR){E=baba||anne?V{.13f*j,.30f,.40f}:V{(SX*.62f)*j,.055f,.27f};hin={.8f*j,-.5f,-.6f};kapa=baba||anne?.95f:.35f;av=baba||anne?V{0,-.3f,1}:V{0,-1,.1f};if(a.joy){E=mix(E,V{(SX+.19f)*j,OY+kl*.74f,.12f},ku);hin=mix(hin,V{1.f*j,0,.1f},ku);kapa=mix(kapa,.03f,ku);av=mix(av,V{0,0,1},ku);}if(a.talk&&j>0){E=mix(E,V{(SX+.10f)*j,OY-.06f,.36f},a.jest);kapa=mix(kapa,.12f,a.jest);av=mix(av,V{0,.4f,1},a.jest);}}
  if(TUT){E={.085f*j,OY-.17f+.02f*sinf(ph),kl*.60f};hin={.9f*j,-.9f,-.3f};kapa=.85f;av={-1.f*j,.1f,.3f};}
  V D=eklem(S,E,kl*.50f,kl*.50f,hin);float R=P.kolR;
  uzuv(d,T,TEN_,S,D,E,0,1,P.ten,[&](float u){return R*mix(1.18f,.80f,u);});V yo=norm(norm(E-D)+V{0,(a.idle&&ada?.45f:0),0});el(d,T,E-norm(E-D)*.01f,yo,av,P.el,P.ten,j,kapa,j);
  if(uzun){float a0=baba?.35f:.10f;uzuv(d,T,CLOTH,S,D,E,a0,.90f,cl*.97f,[&](float u){return (baba?.082f:anne?.066f:.062f)-.012f*u;},20);V e0=kivrim(S,D,E,.84f),e1=kivrim(S,D,E,.90f);Space c={T(e1),T.B*up(norm(e0-e1),Z)};float w=baba?.076f:anne?.060f:.056f;turn(d,CLOTH,c,(kis?BR:cl*.84f),{{-.012f,w*.84f,w*.84f},{-.008f,w*1.10f,w*1.10f},{.030f,w*1.10f,w*1.10f},{.036f,w*.96f,w*.96f}},22,8);}
  if(anne||ada){ // balon kol
   V k0=S+V{(anne?-.050f:-.045f)*j,anne?.034f:.012f,0},k1=kivrim(S,D,E,.30f);float B0=anne?.112f:.098f;d.loft(CLOTH,22,30,[&](float u){float w=B0*powf(sinf(pi*(.006f+.894f*u)),.50f);return Vertex{T(mix(k0,k1,u)),cl*1.02f,gray(w)};});V t=norm(k1-k0);Space c={T(k1),T.B*up(-t,Z)};turn(d,CLOTH,c,anne?C(0x1ba6b4):C(0xf0508f),{{-.022f,B0*.62f,B0*.62f},{-.018f,B0*.74f,B0*.74f},{.018f,B0*.74f,B0*.74f},{.024f,B0*.62f,B0*.62f}},24,8);}
  else{float R0=baba?.092f:.084f,R1=baba?.086f:.088f,ub=baba?.40f:.40f;pat(d,T.child(S+V{-.012f*j,.004f,0}),gray(R0*1.04f),cl,1,0,28,1);uzuv(d,T,CLOTH,S,D,E,.0f,ub,cl,[&](float u){return mix(R0,R1,u/ub);},16);V e0=kivrim(S,D,E,ub-.05f),e1=kivrim(S,D,E,ub);Space c={T(e1),T.B*up(norm(e0-e1),Z)};turn(d,CLOTH,c,baba?C(0xe4e6ea):cl*.86f,{{-.010f,R1*.82f,R1*.82f},{-.008f,R1*1.05f,R1*1.05f},{.016f,R1*1.05f,R1*1.05f},{.020f,R1*.95f,R1*.95f}},26,8);}}
 // ---- kafa ----
  if(getenv("KAFA")){d.verts.clear();d.faces.clear();}   // yalnız kafa: kapak maskotu (tools/maskot.py)
 float nod=a.walk?.03f*sinf(ph*2-.8f):a.run?-.10f+.06f*sinf(ph-.4f):a.joy?-.16f*a.hop-.12f*hiz(a.k-.03f)+.12f*a.sq:a.sad?.30f+.04f*sinf(ph):a.sleep?.34f:a.talk?-.02f+.055f*sinf(ph*2-.6f):.03f*sinf(ph-.7f);
 Space h=T.child({0,P.kafa-.04f,.02f},rx(nod-one*.7f)*ry((OTUR?-.12f:-.24f)-(a.idle?.18f*a.look:a.talk?.09f*sinf(ph):0))*rz(a.talk?.070f*sinf(ph-.5f):a.idle?.055f*a.look+.02f:a.sleep?.16f:a.joy?.05f*sinf(ph):0));V K=P.K;
 kure(d,TEN_,72,56,[&](V q,float u,float){V p=kafaN(K,tau*u,q.y);return Vertex{h(p),P.ten,p};});kisiYuz(d,h,P,a);
 // ---- saç ----
 V sc=P.sac,sk=sc*.80f,sa=sc*1.16f;float lag=a.joy?.10f*hiz(a.k-.07f):0,sal=a.walk?.030f*sinf(ph-.9f):a.run?.03f*sinf(ph*2):a.talk?.018f*sinf(ph-1.0f):a.idle?.012f*sinf(ph-1):0,geri=a.run?.16f:a.walk?.035f:0;
 auto yz=[&](float az,float th,float o){V p=kafaN(K,az,cosf(th));return p+norm(bol(p,K*K))*o;};
 if(anne){ // Onaylı çizimdeki gibi: ortadan ayrık, kulak arkasına atılmış, omuzda dışa kıvrılan yumuşak dalgalar. Tek bütün hacim; tutamlar yüzeye oyulur.
  baslik(d,h,K,sc,.045f,[&](float A){float q=fabsf(A);return key(q,{{0,.50f},{.30f,.56f},{.70f,.72f},{1.05f,.95f},{1.30f,1.22f},{1.62f,1.40f},{1.90f,2.2f},{3.2f,2.45f}});});
  const float te=.40f;   // tel boyunca t: 0 ayrım çizgisi, te kulak hizası, 1 uç.  W: -1 sol ön kenar, 0 ense, +1 sağ ön kenar
  auto tepe=[&](float W,float t){float gx=W*5.5f+.30f*sinf(4.5f*t+W*2.6f)*s(.1f,.5f,t);return powf(fabsf(cosf(pi*gx)),.75f);};
  auto tel=[&](float W,float t,V&n){float j=W<0?-1.f:1.f,w=1-fabsf(W),b0=s(0,1,w),az=mix(1.80f,pi,powf(w,.85f)),z0=mix(.70f,-.55f,b0);
   V D0={0,cosf(z0),sinf(z0)},D1={sinf(az),.03f,cosf(az)};D1=norm(D1);float no=floorf(W*5.5f+.5f),rs=.5f+.5f*sinf(no*2.4f+1.1f);
   float q=min(1.f,t/te),om=acosf(clamp(dot(D0,D1),-1.f,1.f)),so=max(.05f,sinf(om));V D=norm(D0*(sinf((1-q)*om)/so)+D1*(sinf(q*om)/so)+V{.10f,-.10f,.42f}*((1-b0)*sinf(pi*q)*.80f));
   float kab=(.050f+.060f*s(0,.30f,q)+.018f*s(.4f,1,q))*mix(1.f,mix(.18f,1.f,s(0,.20f,w)),1-s(.75f,1.f,q));V p=D*K;n=norm(bol(p,K*K));p=p+n*kab;p.x*=j;n.x*=j;if(t<=te)return p;
   float f=(t-te)/(1-te),L=mix(.66f,.80f,b0)+.09f*rs+.05f*tepe(W,1),ka=7.6f*f+1.5f*w+.5f*j,dal=s(0,.30f,f);
   float a2=az-(1-b0)*.42f*s(0,.55f,f)+dal*.075f*sinf(ka+.9f),R=1+.16f*s(0,.55f,f)+.05f*sinf(pi*f)+dal*.115f*sinf(ka-1.2f)+.20f*powf(f,4.f)*(.5f+.5f*rs)-.10f*b0*s(.2f,1,f);
   V u={sinf(a2)*j,0,cosf(a2)};p={u.x*(K.x+kab)*R+sal*f*f*2,.03f*K.y-L*f+.05f*powf(f,5.f)*rs-lag*f*.8f,u.z*(K.z+kab)*R-.075f*s(0,.6f,f)*(1-b0)-geri*f*f};n=norm(u+V{0,.10f*cosf(ka-1.2f)*dal,0});return p;};
  for(int yuz:{1,-1})d.grid(SAC_,260,84,[&](float u,float v){float W=2*(yuz>0?u:1-u)-1,t=v*.9995f+.0002f;V n;V p=tel(W,t,n);float r=tepe(W,t),y=s(.02f,.30f,t),ke=sqrtf(max(0.f,1-powf(fabsf(W),26.f)))*sqrtf(max(0.f,1-powf(t,18.f)));
   float ince=.0045f*sinf(W*92+4*sinf(t*4+W*5))*y,g=(.030f+mix(.020f,.058f,s(.2f,.95f,t))*y*(r-.35f)+ince)*ke;p=p+n*(yuz>0?g:-.034f*ke);
   return Vertex{h(p),mix(sk*.80f,sa,.18f+.72f*r)*(1+.05f*sinf(W*41+3*t)),{W*1.7f,0,t*.42f}};});
  // öne düşen birkaç kalın lüle: bütünün üstünde, aynı akışı izler
  for(int j:{-1,1})for(int i=0;i<4;i++){float W0=j*(.985f-.20f*i),z=rnd(i*7+j+5),t0=.10f+.10f*i;vector<V> Q;for(int m=0;m<11;m++){float t=mix(t0,.93f+.06f*z,m/10.f);V n;V p=tel(W0+j*(.030f*sinf(6*t+i)),t,n);Q.push_back(p+n*(-.045f+.080f*s(0,.35f,m/10.f)+.018f*sinf(pi*m/10.f)));}
   V n;tel(W0,.7f,n);tutam(d,h,Q,n,.074f+.014f*z,.044f,i&1?sc*1.04f:sa,.10f,.06f,56);}
  for(int j:{-1,1})pat(d,h.child({K.x*1.05f*j,-.165f,.0f}),gray(.028f),C(0xffc93c),1,0,16,1,PANE);}
 auto kisa=[&](float A){float q=fabsf(A);return key(q,{{0,.92f},{.55f,.98f},{.95f,1.16f},{1.18f,1.62f},{1.30f,1.66f},{1.50f,1.30f},{1.78f,1.36f},{2.05f,2.10f},{3.2f,2.35f}});};
 if(baba){baslik(d,h,K,sc,.052f,kisa);
  if(!kis)for(int i=0;i<22;i++){float z=rnd(i*7+1),q=(i%11)/10.f,b=mix(-1.10f,1.02f,q),kt=i/11;float yk=(.070f+.040f*z)*(kt?.75f:1);V p0=yz(b,kt?.62f:.93f+.07f*sinf(i*2.1f),.018f),p1=yz(b*.95f+.05f,kt?.42f:.66f,.075f+yk*.62f),p2=yz(b*.80f+.25f,kt?.24f:.38f,.070f+yk*.92f),p3=p2+V{.15f+.05f*z,.020f+.045f*z-.05f*lag*8*.2f,-.10f-.05f*z};
   tutam(d,h,{p0,p1,p2,p3},V{0,1,.5f},.092f+.018f*z,.046f,i%3==0?sk:i%3==1?sc:sa,.10f,.70f,20);}
  for(int i=0;i<12;i++){float z=rnd(i*3+8),b=mix(1.35f,tau-1.35f,i/11.f);tutam(d,h,{yz(b+.05f,.55f,.055f),yz(b,.95f,.070f),yz(b,1.30f,.062f),yz(b,1.56f,.040f)},V{sinf(b),.3f,cosf(b)},.092f,.026f,i&1?sc:sk,.30f,.7f,16);}}
 if(uras){baslik(d,h,K,sc,.052f,kisa);
  if(!kis)for(int i=0;i<30;i++){int s0=i/10;float z=rnd(i*11+5),q=(i%10+.5f*(s0&1))/9.5f,b=mix(-1.45f,1.45f,q)+(s0==2?pi:0),t0=s0==0?.72f:s0==1?.35f:.75f;V p0=yz(b,t0+.12f,.02f),p1=yz(b,t0,.10f+.03f*z),n=norm(V{sinf(b)*.55f+.38f,s0==2?.55f:.95f,cosf(b)*(s0==0?.20f:.5f)});V p2=p1+n*(.085f+.02f*z),p3=p2+norm(n+V{.45f,-.20f,-.1f})*(.10f+.05f*z)-Y*lag*.4f;
   tutam(d,h,{p0,p1,p2,p3},V{-.3f,.4f,1},.088f+.02f*z,.046f,i%3==0?sk*1.06f:i%3==1?sc:sa,.03f,.85f,18);}
  for(int i=0;i<8;i++){float z=rnd(i*13+2),b=mix(-.86f,.92f,i/7.f);tutam(d,h,{yz(b+.30f,.40f,.085f),yz(b+.16f,.70f,.098f),yz(b,.98f,.060f),yz(b-.13f,1.13f+.07f*z,.034f)},V{0,.4f,1},.088f,.034f,i&1?sa:sc,.05f,.9f,18);}
  for(int i=0;i<10;i++){float b=mix(1.45f,tau-1.45f,i/9.f);tutam(d,h,{yz(b,.75f,.060f),yz(b,1.10f,.075f),yz(b,1.45f,.060f),yz(b,1.72f,.055f)},V{sinf(b),.3f,cosf(b)},.10f,.030f,i&1?sc:sk*1.06f,.08f,.8f,16);}}
 if(ada){baslik(d,h,K,sc,.052f,[&](float A){float q=fabsf(A);return key(q,{{0,.86f},{.6f,1.0f},{1.0f,1.22f},{1.22f,1.62f},{1.32f,1.62f},{1.52f,1.28f},{1.80f,1.34f},{2.1f,2.10f},{3.2f,2.35f}});});
  for(int i=0;i<9;i++){float q=i/8.f,b=mix(-.92f,.92f,q),e=b*b;tutam(d,h,{yz(b*.25f,.18f,.060f),yz(b*.62f,.55f,.082f),yz(b*.92f,.90f,.070f),yz(b*1.03f+(b>0?.05f:-.05f),1.16f+.16f*e+(i==4?.03f:0),.036f)},V{0,.4f,1},.094f-.02f*fabsf(q-.5f),.032f,i%3==0?sa:i&1?sc:sk*1.08f,.10f,.6f,20);}
  for(int j:{-1,1}){V t={K.x*1.06f*j,K.y*.50f,-.07f};for(int i=0;i<3;i++)d.ring(PANE,h(t+V{(.016f*i-.012f)*j,.010f*i,0}),h.B*rz(j*.52f)*ry(pi/2),.070f,.021f,C(0xffc93c),30,10);
   for(int i=0;i<13;i++){float z=rnd(i*17+j+3),q=tau*i/13;V u={0,cosf(q),sinf(q)};float o=.090f*(i%2?1:.55f),Ln=.70f+.12f*z;vector<V> Q={t+u*.035f,t+V{.105f*j,.075f,0}+u*(o*.95f)};
    for(int m=0;m<5;m++){float v=m/4.f,dal=.046f*sinf(6.4f*v+z*1.2f);Q.push_back(t+V{(.205f+.055f*sinf(pi*v)+dal+.11f*powf(v,3.f))*j+u.y*o*.85f*(1-.25f*v)+sal*v*2.2f,.03f-Ln*v+u.y*o*.2f-lag*v*1.1f,u.z*o*1.35f*(1-.15f*v)-geri*v*.9f+.012f*sinf(6*v+z*4)});}
    tutam(d,h,Q,V{1.f*j,0,u.z},.100f+.018f*z,.056f,i%3==0?sk:i%3==1?sc:sa,.12f,.40f,30);}}}
 if(kis){Space b=h.child({0,.02f,-.015f},rx(-.16f));float e=anne?.150f:ada?.118f:uras?.150f:.118f;V Kb=K+gray(e);const float TH=1.10f;   // bere: örgü çizgili kubbe, kalın kıvrım, ponpon
  d.grid(CLOTH,96,30,[&](float u,float v){float A=tau*u,t=max(.001f,v*TH),o=.010f*powf(fabsf(cosf(A*14)),.6f);V p={Kb.x*sinf(t)*sinf(A),Kb.y*cosf(t)*(1.10f),Kb.z*sinf(t)*cosf(A)};V n=norm(bol(p,Kb*Kb));return Vertex{b(p+n*o),BR*(.90f+.14f*powf(fabsf(cosf(A*14)),.6f)),{u*2,v,0}};},true);
  float y0=Kb.y*cosf(TH)*1.10f;d.grid(CLOTH,96,16,[&](float u,float v){float A=tau*u,q=tau*v,o=.008f*powf(fabsf(cosf(A*22)),.6f);float r=.046f+o;V p={(Kb.x*sinf(TH)+.016f+r*.80f*cosf(q))*sinf(A),y0+r*1.35f*sinf(q),(Kb.z*sinf(TH)+.016f+r*.80f*cosf(q))*cosf(A)};return Vertex{b(p),(ada||uras?BR2:BR*.86f),{u*3,v*.3f,0}};},true);
  Space pp=b.child({0,Kb.y*1.10f+.055f,0});pat(d,pp,gray(.075f),BR2,1,.10f,30,1);for(int i=0;i<26;i++){float z=1-2*(i+.5f)/26,w=i*2.39996f,r=sqrtf(1-z*z);pat(d,pp.child(V{r*cosf(w),z,r*sinf(w)}*.062f),gray(.034f),BR2,1,0,10,1);}}
}
bool insanCiz(Stage&d,const string&ad0,const Act&a){auto C=[](unsigned x){return rgb(x);};Kisi P;string ad=ad0;for(auto&[ek,m]:{pair<string,int>{"_bahar",1},{"_kis",2}})if(ad.size()>ek.size()&&ad.substr(ad.size()-ek.size())==ek){ad.resize(ad.size()-ek.size());P.mev=m;}P.ad=ad;V ten=C(0xffc096);
 if(ad=="anne3"){P.kiz=1;P.ten=ten;P.sac=C(0x632a16);P.kas=C(0x4a2114);P.iris=C(0x7a4320);P.kalca=1.00f;P.omuz=.60f;P.kafa=1.155f;P.omuzX=.235f;P.kol=.70f;P.kolR=.050f;P.K={.375f,.415f,.365f};P.goz=.62f;}
 else if(ad=="baba3"){P.ten=C(0xf6b488);P.sac=C(0x4a2a1c);P.kas=C(0x33190f);P.iris=C(0x6b3a1c);P.kalca=1.01f;P.omuz=.63f;P.kafa=1.165f;P.omuzX=.250f;P.kol=.76f;P.kolR=.062f;P.bacX=.112f;P.K={.375f,.415f,.365f};P.goz=.58f;P.el=1.15f;}
 else if(ad=="ada3"){P.kiz=P.cocuk=1;P.ten=ten;P.sac=C(0x9a5226);P.kas=C(0x5e2f16);P.iris=C(0x8a4c22);P.kalca=.60f;P.omuz=.40f;P.kafa=.885f;P.omuzX=.172f;P.kol=.48f;P.kolR=.043f;P.bacX=.085f;P.K={.400f,.400f,.375f};P.goz=.67f;P.el=.88f;}
 else if(ad=="uras3"){P.cocuk=1;P.ten=ten;P.sac=C(0xf7b92c);P.kas=C(0x9a5f1e);P.iris=C(0x2f93dc);P.kalca=.64f;P.omuz=.43f;P.kafa=.920f;P.omuzX=.200f;P.kol=.50f;P.kolR=.046f;P.bacX=.095f;P.K={.400f,.405f,.375f};P.goz=.66f;P.el=.90f;}
 else return false;insan(d,P,a);return true;}
