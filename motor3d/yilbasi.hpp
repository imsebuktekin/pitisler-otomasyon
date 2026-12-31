#pragma once
#define C(x) rgb(x)
// Yılbaşı eşyaları (31 Aralık bölümü): ağacın üç hâli, süsler, yıldız, ışık dizisi, hediye, süs kutusu, kurabiye tabağı, kardan adam, gece yarısı saati.
void yildizCiz(Stage&d,Space t,float R,V c,float kal=.30f){for(int on:{1,-1})d.grid(PANE,50,8,[&](float u,float v){float q=u*tau,k=fabsf(frac(u*5+.5f)*2-1);float r=R*mix(.47f,1.f,powf(1-k,1.15f))*v;V p={r*sinf(q)*on,r*cosf(q),on*kal*R*(1-powf(v,1.6f))};return Vertex{t(p),c*(1.06f-.12f*k),p};},true);}
void susTop(Stage&d,Space t,float R,V c,bool serit=true){pat(d,t,gray(R),c,1,0,24,1,PANE);if(serit)d.ring(PANE,t(0,0,0),t.B*rx(pi/2),R*.965f,R*.065f,wht,30,8);silindir(d,t.child({0,R*1.03f,0},rz(pi/2)),R*.24f,R*.16f,SARI,PANE,16);d.ring(PANE,t({0,R*1.32f,0}),t.B,R*.15f,R*.05f,SARI,16,6);}
const V SUSR[5]={KIRMIZI,SARI,MAVI,rgb(0xf06cb0),rgb(0x9a5be0)};
// asama 1: birkaç süs · 2: bütün süsler · 3: süsler + ışıklar + yıldız
// nc: takılı renk sayısı (1 kırmızı, 2 +sarı, 3 +mavi; renk sırası dersi, 2026-12-31 denetçi) · isik: yanan ışıklar · yildiz: tepede yıldız
void yilbasiAgaci(Stage&d,Space r,int nc,bool isik,bool yildiz,float ph){const float k=1.15f;cam(d,r,k,C(0x35924a));
 silindir(d,r.child({0,.13f,0},rz(pi/2)),.30f,.13f,KIRMIZI,PANE,40,-1,.06f);d.ring(PANE,r(0,.25f,0),r.B*rx(pi/2),.30f,.035f,SARI,40,8);
 auto yer=[&](int i,float t,float v,float dis){float y=.38f+.42f*i,R=.68f-.14f*i,w=R*powf(1-v,.85f)*(1+.07f*sinf(t*7+i)*(1-v))+dis;return V{w*cosf(t),y+.68f*v-(1-v)*.05f*(1+sinf(t*7+i)),w*sinf(t)}*k;};
 int s=0;for(int i=0;i<4;i++){int n=7-i;for(int j=0;j<n;j++,s++){if(s%3>=nc)continue;float t=tau*(j+.5f*(i&1))/n+.35f;const V RS[3]={KIRMIZI,SARI,MAVI};susTop(d,r.child(yer(i,t,.10f,.03f)),.088f-.006f*i,RS[s%3],j%2==0);}}
 if(!isik)return;
 for(int i=0;i<4;i++){int n=12-2*i;for(int j=0;j<n;j++){float t=tau*(j+.25f)/n,v=.36f+.05f*sinf(t*3);V c[4]={rgb(0xffe27a),rgb(0xff8f7a),rgb(0x8fe0ff),rgb(0xb6ff9a)};pat(d,r.child(yer(i,t,v,.035f)),gray(.036f),c[(j+i)%4]*(1.05f+.22f*sinf(ph*2+j*1.7f+i)),1,0,12,1,GLOW_);}}
 if(yildiz)yildizCiz(d,{r(0,2.70f,0),M{}},.27f,C(0xffc928));}
bool yilbasiCiz(Stage&d,const string&ad,const Act&a){Space e={{0,0,0},ry(.30f)};
 if(ad=="yilbasi_agaci"||(ad.rfind("yilbasi_agaci",0)==0&&ad.size()==14)){char c=ad.back();int nc=c=='1'?1:c=='2'?2:3;yilbasiAgaci(d,e,nc,c=='4'||c=='i',c=='i',a.ph);return true;}
 // Priz ve fiş (güvenlik dersi: fişi yalnız büyükler takar): priz duvar kapağı, priz_fisli takılı fişli hâli, fis elde taşınan kablolu fiş
 if(ad=="priz"||ad=="priz_fisli"){Space t={{0,0,0},ry(.15f)};kutu(d,t.child({0,.62f,0}),{.42f,.42f,.08f},C(0xf4f1ea),.25f,PANE,40);pat(d,t.child({0,.62f,.08f}),{.27f,.27f,.03f},C(0xe2ddd2),1,0,32,1,PANE);
  if(ad=="priz"){for(int j:{-1,1})pat(d,t.child({.10f*j,.62f,.11f}),{.045f,.045f,.02f},C(0x3a3a3a),1,0,16,1,PANE);}
  else{kutu(d,t.child({0,.62f,.22f}),{.17f,.17f,.14f},C(0xffffff),.35f,PANE,30);d.tube(CLOTH,40,8,[&](float u){return t(V{.05f*sinf(u*5),.62f-.62f*u,.36f+.25f*u});},C(0x2f7d46),.035f,.035f);}return true;}
 if(ad=="fis"){Space t={{0,0,0},ry(.35f)};kutu(d,t.child({0,.80f,0}),{.30f,.30f,.24f},C(0xffffff),.35f,PANE,30);for(int j:{-1,1})silindir(d,t.child({.11f*j,1.18f,0},rz(pi/2)),.035f,.12f,C(0xc9ccd2),PANE,12);
  d.tube(CLOTH,40,8,[&](float u){return t(V{.25f*sinf(u*4),.52f-.45f*u,-.35f*u});},C(0x2f7d46),.04f,.04f);return true;}
 if(ad.rfind("sus_",0)==0&&ad!="sus_kutusu"){V c=ad=="sus_kirmizi"?KIRMIZI:ad=="sus_sari"?SARI:MAVI;susTop(d,{{0,.95f,0},ry(.3f)*rx(.16f)},.80f,c);return true;}
 if(ad=="yildiz"){yildizCiz(d,{{0,1.05f,0},ry(-.28f)},1.05f,C(0xffc928));return true;}
 if(ad=="hediye"){V c=KIRMIZI,s=SARI;Space t={{0,0,0},ry(.55f)};kutu(d,t.child({0,.62f,0}),{.72f,.62f,.72f},c,.08f,PANE,50);kutu(d,t.child({0,1.30f,0}),{.80f,.14f,.80f},c*1.02f,.2f,PANE,50);
  for(int i:{0,1}){V q=i?V{.735f,.63f,.13f}:V{.13f,.63f,.735f};kutu(d,t.child({0,.62f,0}),q,s,.1f,CLOTH,40);V w=i?V{.815f,.15f,.135f}:V{.135f,.15f,.815f};kutu(d,t.child({0,1.305f,0}),w,s,.15f,CLOTH,40);}
  for(int j:{-1,1})d.grid(CLOTH,40,8,[&](float u,float v){float q=u*tau;V p={j*(.30f-.30f*cosf(q)),1.46f+.26f*sinf(q)*(.55f+.45f*(1-cosf(q))*.5f)+.12f*(1-cosf(q)),(v-.5f)*.30f};return Vertex{t(p),s*(.92f+.10f*v),p};});
  for(int j:{-1,1})d.grid(CLOTH,40,8,[&](float u,float v){float q=u*tau;V p={(v-.5f)*.02f+j*(.285f-.285f*cosf(q)),1.46f+.24f*sinf(q)*(.55f+.45f*(1-cosf(q))*.5f)+.12f*(1-cosf(q)),(.5f-v)*.30f};return Vertex{t(p),s*.8f,p};});
  pat(d,t.child({0,1.52f,0}),{.13f,.12f,.17f},s*.95f,1,0,24,1,CLOTH);return true;}
 if(ad=="isik_dizisi"){auto f=[&](float u){return V{-1.55f+3.1f*u,1.25f+.55f*sq(2*u-1)*1.2f,.1f*sinf(u*9)};};d.tube(CLOTH,80,8,f,C(0x2f7d46),.032f,.032f);V c[5]={KIRMIZI,SARI,MAVI,YESIL,rgb(0xf06cb0)};
  for(int i=0;i<9;i++){V p=f((i+.5f)/9);silindir(d,{p+V{0,-.09f,0},rz(pi/2)},.065f,.07f,C(0x2f7d46),PANE,16);d.globe(GLOW_,24,18,[&](V q,float,float){V m={.125f*q.x*(1+.25f*q.y),.19f*q.y,.125f*q.z*(1+.25f*q.y)};return Vertex{p+V{0,-.32f,0}+m,c[i%5]*(1.08f+.2f*sinf(a.ph*2+i)),m};});}return true;}
 if(ad=="sus_kutusu"){Space t={{0,0,0},ry(.45f)};V c=C(0xc98f55);kutu(d,t.child({0,.10f,0}),{.95f,.08f,.70f},c*.8f,.1f,CLOTH);for(int j:{-1,1}){kutu(d,t.child({0,.48f,.68f*j}),{.95f,.44f,.045f},c,.12f,CLOTH);kutu(d,t.child({.93f*j,.48f,0}),{.045f,.44f,.70f},c*.94f,.12f,CLOTH);kutu(d,t.child({1.13f*j,.86f,0},rz(-.5f*j)),{.24f,.035f,.68f},c*1.05f,.12f,CLOTH);}
  yildizCiz(d,t.child({0,.48f,.74f}),.24f,SARI,.12f);for(int i=0;i<11;i++){float x=-.66f+.33f*(i%5)+(i>4?.08f:0),z=i<5?.32f:i<10?-.12f:-.45f;susTop(d,t.child({x*(i<10?1:0),.86f+(i<5?0:.12f),z},rz(.4f*sinf(i*2.f))),.19f,SUSR[i%5],i%2);}yildizCiz(d,t.child({.30f,1.20f,-.36f},rz(.25f)),.30f,C(0xffc928));return true;}
 if(ad=="kurabiye"){Space t={{0,.42f,0},rx(.34f)};silindir(d,t.child({0,.0f,0},rz(pi/2)),1.10f,.05f,wht,PANE,60,-1,.03f);d.ring(PANE,t(0,.07f,0),t.B*rx(pi/2),1.05f,.05f,KIRMIZI,60,8);V b=C(0xd9964e);
  for(int i=0;i<6;i++){float q=tau*i/6,R=i<5?.60f:0;q=tau*i/5;Space k=t.child({R*cosf(q),.15f+(i==5?.10f:0),R*sinf(q)},rx(-pi/2)*rz(.3f*i));if(i%2==0||i==5){yildizCiz(d,k,.40f,b,.22f);yildizCiz(d,k.child({0,0,.035f}),.25f,i==5?C(0xffd23e):C(0xff9ec4),.28f);}else{silindir(d,k.child({},ry(pi/2)),.30f,.06f,b,CLOTH,40,-1,.12f);silindir(d,k.child({0,0,.05f},ry(pi/2)),.22f,.04f,wht,CLOTH,36,-1,.1f);}
   for(int j=0;j<5;j++){float w=tau*j/5+.4f;pat(d,k.child({.12f*cosf(w),.12f*sinf(w),i%2==0||i==5?.105f:.10f}),gray(.026f),SUSR[(i+j)%5],1,0,10,1,PANE);}}return true;}
 if(ad=="kardan_adam"){Space t={{0,.0f,0},ry(.28f)};pat(d,t.child({0,.66f,0}),{.80f,.70f,.76f},wht,2,.015f,40,1,CLOTH);pat(d,t.child({0,1.52f,0}),{.56f,.52f,.54f},wht,3,.012f,36,1,CLOTH);Space b=t.child({0,2.22f+.02f*sinf(a.ph),0});pat(d,b,{.44f,.42f,.43f},wht,4,.01f,36,1,CLOTH);
  for(int j:{-1,1})goz(d,b.child({.155f*j,.08f,.365f}),.78f,j,a,rgb(0x3a78c8),false);d.loft(CLOTH,14,14,[&](float u){return Vertex{b(0,-.05f-.03f*u,.38f+.42f*u),TURUNCU,gray(.085f*(1-u)+.008f)};});d.tube(CLOTH,20,8,[&](float u){float x=2*u-1;return b(.17f*x,-.22f+.07f*x*x,.375f-.03f*x*x);},dark,.018f);
  d.ring(CLOTH,t({0,1.90f,0}),t.B*rx(pi/2),.40f,.11f,KIRMIZI,44,14);kutu(d,t.child({.26f,1.60f,.46f},rz(.12f)*rx(-.12f)),{.11f,.28f,.045f},KIRMIZI,.35f,CLOTH);silindir(d,b.child({0,.36f,0},rz(pi/2)),.50f,.035f,C(0x33405f),CLOTH,44);silindir(d,b.child({0,.60f,0},rz(pi/2)),.32f,.26f,C(0x33405f),CLOTH,44);silindir(d,b.child({0,.45f,0},rz(pi/2)),.335f,.07f,KIRMIZI,CLOTH,44);
  for(int i=0;i<3;i++)pat(d,t.child({0,1.74f-.24f*i,.50f+.045f*(i==1)}),gray(.055f),dark,1,0,14,1,PANE);for(int j:{-1,1}){V p={.50f*j,1.62f,.05f},q={1.10f*j,1.95f,.18f};boru(d,t,p,q,.038f,C(0x7a4c2c));for(int m:{-1,1})boru(d,t,mix(p,q,.72f),mix(p,q,.95f)+V{.02f*j,.16f*m,.0f},.024f,C(0x7a4c2c));}return true;}
 if(ad=="saat"){Space t={{0,1.3f,0},ry(-.18f)};silindir(d,t.child({},ry(pi/2)),1.12f,.13f,C(0xe2583f),PANE,70,-1,.05f);silindir(d,t.child({0,0,.09f},ry(pi/2)),.96f,.06f,wht,PANE,70,-1,.02f);for(int i=0;i<12;i++){float q=tau*i/12;Space k=t.child({.80f*sinf(q),.80f*cosf(q),.165f},rz(-q));kutu(d,k,{i%3?.022f:.040f,i%3?.05f:.085f,.012f},i==0?KIRMIZI:C(0x33405f),.3f,CLOTH,12);}
  kutu(d,t.child({-.012f,.24f,.18f},rz(.035f)),{.050f,.30f,.018f},C(0x33405f),.3f,CLOTH,20);kutu(d,t.child({.012f,.32f,.21f}),{.032f,.40f,.016f},KIRMIZI,.3f,CLOTH,20);pat(d,t.child({0,0,.22f}),gray(.075f),SARI,1,0,20,1,PANE);for(int j:{-1,1}){pat(d,t.child({.62f*j,1.10f,0}),{.27f,.23f,.22f},SARI,1,0,28,1,PANE);boru(d,t,{.62f*j,-.92f,0},{.80f*j,-1.26f,0},.08f,SARI);}return true;}
 return false;}
#undef C
