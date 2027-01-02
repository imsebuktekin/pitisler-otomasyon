#pragma once
// Pazartesi-çarşamba konuları (kullanıcı, 2026-12-23): karton yapımları, yüzlü sebzeler, balonlar, yürüyen merdiven.
bool yapimEsya(Stage&d,const string&ad,const Act&a,int kare,int n){auto C=[](unsigned h){return rgb(h);};
 V K=C(0xd9a869),K2=C(0xbf8a4c),BANT=C(0xf0d9a8),kirmizi=C(0xe5484d),mavi=C(0x3f86e8),sari=C(0xffcf3f),yesil=C(0x4fae3a);
 float hop=a.joy?.22f*a.hop:0,ph=a.ph;
 if(ad=="karton_kutu"){Space t={{0,0,0},ry(.45f)};float h=.50f;for(int j:{-1,1}){kutu(d,t.child({0,h,.62f*j}),{.80f,h,.035f},K,.15f,CLOTH);kutu(d,t.child({.78f*j,h,0}),{.035f,h,.62f},K*.94f,.15f,CLOTH);
   kutu(d,t.child({0,2*h+.13f,.62f*j+.24f*j},rx(j*1.05f)),{.78f,.30f,.028f},K*1.05f,.15f,CLOTH);kutu(d,t.child({.78f*j+.24f*j,2*h+.10f,0},rz(-j*1.10f)),{.028f,.28f,.60f},K*1.02f,.15f,CLOTH);}
  kutu(d,t.child({0,.05f,0}),{.76f,.04f,.60f},K2,.15f,CLOTH);kutu(d,t.child({0,h,.66f}),{.09f,h*.98f,.012f},BANT,.15f,CLOTH);return true;}
 if(ad=="karton_ev"){Space t={{0,0,0},ry(.38f)};kutu(d,t.child({0,.72f,0}),{1.0f,.72f,.78f},K,.10f,CLOTH);
  // üçgen alınlık ve iki çatı kapağı
  for(int j:{-1,1})for(int i=0;i<9;i++){float y=1.44f+.085f*i;kutu(d,t.child({0,y,.75f*j}),{max(.04f,.98f*(1-(i+.5f)/9.2f)),.050f,.03f},K*.97f,.10f,CLOTH);}
  for(int j:{-1,1}){kutu(d,t.child({.56f*j,1.86f,0},rz(-j*.67f)),{.76f,.045f,.98f},C(0xe9785e),.12f,CLOTH);for(int i=0;i<3;i++)kutu(d,t.child({(.24f+.32f*i)*j,2.12f-.255f*i+.045f,0},rz(-j*.67f)),{.035f,.02f,.97f},C(0xfff0dc),.2f,CLOTH);}
  kutu(d,t.child({-.02f,.50f,.79f}),{.27f,.47f,.03f},C(0x5bb7d8),.15f,CLOTH);pat(d,t.child({.15f,.50f,.84f}),gray(.045f),sari,1,0,18,1,PANE);
  for(int j:{-1,1}){Space w=t.child({.64f*j,.86f,.79f});kutu(d,w,{.20f,.20f,.025f},C(0xfff6dc),.12f,CLOTH);kutu(d,w.child({0,0,.025f}),{.022f,.20f,.012f},K2,.2f,CLOTH);kutu(d,w.child({0,0,.025f}),{.20f,.022f,.012f},K2,.2f,CLOTH);}
  pat(d,t.child({0,1.76f,.79f}),{.13f,.13f,.03f},kirmizi,1,0,24,1);for(int j:{-1,1})kutu(d,t.child({.97f*j,.72f,.785f}),{.045f,.70f,.012f},BANT,.15f,CLOTH);
  for(int i=0;i<4;i++){V r[4]={kirmizi,sari,mavi,yesil};kutu(d,t.child({1.015f,.30f+.26f*i,-.30f+.16f*(i%2)}),{.012f,.075f,.12f},r[i],.3f,CLOTH);}return true;}
 if(ad.find("karton_araba")==0){bool by=ad!="karton_araba";V kirmizi=ad=="karton_araba_mavi"?mavi:ad=="karton_araba_sari"?C(0xffc21f):ad=="karton_araba_yesil"?yesil:C(0xe5484d);float y=.10f+.03f*sinf(ph*2)*(a.walk||a.run||a.joy);Space t={{0,y,0},ry(.35f)};kutu(d,t.child({0,.62f,0}),{1.22f,.34f,.62f},by?kirmizi:K,.10f,CLOTH);
  for(int j:{-1,1})kutu(d,t.child({-.18f,1.22f,.57f*j}),{.60f,.30f,.03f},K*1.04f,.12f,CLOTH);kutu(d,t.child({-.80f,1.22f,0}),{.03f,.30f,.58f},K*.95f,.12f,CLOTH);kutu(d,t.child({-.18f,1.54f,0}),{.68f,.04f,.66f},kirmizi,.12f,CLOTH);
  kutu(d,t.child({-.18f,1.22f,.60f}),{.40f,.17f,.015f},C(0xaee3f7),.2f,CLOTH);kutu(d,t.child({0,.62f,.63f}),{1.20f,.07f,.012f},by?C(0xfdf6e6):kirmizi,.2f,CLOTH);
  for(int i:{-1,1})for(int j:{-1,1}){Space w=t.child({.72f*i,.26f,.68f*j});d.grid(CLOTH,44,3,[&](float u,float v){float q=u*tau;V p={.36f*v*cosf(q),.36f*v*sinf(q),.05f*j};return Vertex{w(p),v>.7f?C(0x4b5a86):C(0xfdf6e6),p};},false);d.ring(CLOTH,w(0,0,0),w.B,.35f,.055f,C(0x4b5a86),40,12);pat(d,w.child({0,0,.05f*j}),{.09f,.09f,.05f},sari,1,0,18,1);}
  for(int j:{-1,1})pat(d,t.child({1.22f,.70f,.36f*j}),{.05f,.13f,.13f},C(0xfff0a8),1,0,22,1);kutu(d,t.child({1.23f,.44f,0}),{.03f,.05f,.34f},C(0xfdf6e6),.3f,CLOTH);return true;}
 if(ad=="brokoli"||ad=="domates"||ad=="patlican"||ad=="sebze_havuc"){bool b=ad=="brokoli",dm=ad=="domates",p=ad=="patlican";Space t={{0,hop,0},rz(.05f*sinf(ph)*(a.talk||a.joy))};V g=b?C(0x9fd06a):dm?C(0xe8453c):p?C(0x7a48b0):C(0xff8a24);
  float cy=dm?.86f:.95f;V R=b?V{.50f,.80f,.46f}:dm?V{.92f,.80f,.86f}:p?V{.62f,.92f,.58f}:V{.60f,.95f,.55f};
  if(ad=="sebze_havuc")d.grid(CLOTH,56,60,[&](float u,float v){float y=1.72f-1.70f*v,r=.62f*powf(1-powf(v,2.0f),.62f)*powf(min(1.f,v*7+.02f),.45f)*(1+.016f*sinf(v*44));r=max(r,.0008f);V q={r*sinf(u*tau),y,r*cosf(u*tau)};return Vertex{t(q),g*(1-.08f*bell((frac(v*7)-.5f)*6)),q};},true);
  else pat(d,t.child({0,cy,0}),R,g,3,.006f,60,dm?.92f:.95f);
  if(b){V k=C(0x3f9a3c);for(int i=0;i<11;i++){float q=tau*i/10,r=i==10?0:.50f+.06f*(i%2),y=i==10?2.02f:1.66f+.12f*(i%3);pat(d,t.child({r*sinf(q),y,r*cosf(q)*.85f-.06f}),gray(i==10?.44f:.33f),i%2?k:k*1.12f,5+i,.050f,34,1,FUR_);}}
  else {int m=dm?6:7;float y=dm?1.60f:p?1.82f:1.66f;for(int i=0;i<m;i++){float f=tau*i/m;bool hv=!dm&&!p;d.loft(CLOTH,18,12,[&](float u){float w=.10f*powf(sinf(pi*min(1.f,.10f+.88f*u)),.8f)+.012f;return Vertex{t((hv?.30f:.46f)*sinf(f)*u,y+(hv?.60f*u:.10f*sinf(pi*u)-.13f*u*u),(hv?.30f:.44f)*cosf(f)*u),i%2?C(0x4fae3a):C(0x3a9430),{w,w*.5f,0}};});}boru(d,t,{0,y-.02f,0},{.05f,y+.26f,0},.06f,C(0x3a9430),.05f);}
  // kollar ve bacaklar
  float kal=a.joy?.55f+.4f*a.hop:a.talk?.35f*(.5f+.5f*sinf(ph)):0;for(int j:{-1,1}){float ex=dm?.88f:p?.56f:b?.44f:.52f;boru(d,t,{ex*j,cy-.02f,0},{(ex+.34f)*j,cy-.20f+.62f*kal,.10f},.065f,g*.82f,.06f);pat(d,t.child({(ex+.36f)*j,cy-.20f+.64f*kal,.10f}),gray(.105f),C(0xfff4e0),1,0,20,1);}
  float zy=dm?.86f*.975f:b?.455f:p?.57f:.60f;yuz(d,{t.p+Y*(cy+(b?.12f:.05f))+Z*zy,rx(0)},.20f,.10f,-.17f,a,kare,n,b?.86f:1.02f,.14f);return true;}
 if(ad.find("balon_")==0){V c=ad=="balon_kirmizi"?kirmizi:ad=="balon_mavi"?mavi:ad=="balon_yesil"?yesil:sari;Space t={{.05f*sinf(ph),.10f+.05f*sinf(ph*1.0f+1)+hop,0},rz(.05f*sinf(ph))};
  d.grid(PANE,60,60,[&](float u,float v){float q=pi*v,r=.74f*sinf(q)*(1-.18f*v),y=1.95f+.86f*cosf(q)-(v>.85f?.10f*(v-.85f)/.15f:0);r=max(r,.0008f);V p={r*sinf(u*tau),y,r*cosf(u*tau)};return Vertex{t(p),c,p};},true);
  pat(d,t.child({0,.96f,0}),{.10f,.07f,.10f},c*.85f,1,0,18,1);pat(d,t.child({-.28f,2.36f,.52f},ry(-.45f)*rx(-.4f)),{.10f,.17f,.03f},C(0xffffff),1,0,20,1,PANE);d.tube(CLOTH,40,8,[&](float u){return t(.09f*sinf(u*7+ph)*u,.92f-.95f*u,0);},C(0xfdf6e6),.018f,.018f);return true;}
 // Dere (masal köprüsü, 2026-12-31): yere yayılmış uzun, dalgalı kenarlı buz mavisi su şeridi; sıçrama yok
 if(ad=="dere"){V c=C(0x7cc4ee),k=C(0xd9f1ff);d.grid(PANE,96,16,[&](float u,float v){float q=u*tau,b=1+.05f*sinf(q*7+.4f)+.03f*sinf(q*3+1);V p={2.3f*b*v*sinf(q),.015f+.03f*sqrtf(max(0.f,1-v*v)),.62f*b*v*cosf(q)};return Vertex{p,v>.88f?k:c*(1.f+.08f*(1-v)),p};},true);
  for(int i=0;i<5;i++){float x=-1.5f+.75f*i,z=.18f*((i*3)%3-1);d.tube(CLOTH,24,6,[&](float u){return V{x+.36f*(u-.5f),.05f,z+.03f*sinf(u*6.3f)};},k,.022f,.022f);}return true;}
 // Renk karıştırma (cuma yaratıcılık, 2026-12-24): boya_<renk> dolu kova, dokuk_<renk> devrilmiş ve boyası akan kova, golet_<renk> sıçrayan boya gölü
 if(ad.find("boya_")==0||ad.find("dokuk_")==0||ad.find("golet_")==0){string r=ad.substr(ad.find('_')+1);V c=r=="kirmizi"?kirmizi:r=="mavi"?mavi:r=="yesil"?C(0x3fbf4a):r=="turuncu"?C(0xff8a24):r=="mor"?C(0x8a4fd0):sari,M=C(0xf2f5fa),M2=C(0xa9b6cc);
  auto leke=[&](Space t,float rx_,float rz_,float dal){d.grid(PANE,72,14,[&](float u,float v){float q=u*tau,b=1+dal*sinf(q*5+.7f)+dal*.6f*sinf(q*3+2);V p={rx_*b*v*sinf(q),.02f+.13f*sqrtf(max(0.f,1-v*v)),rz_*b*v*cosf(q)};return Vertex{t(p),c,p};},true);};
  auto kova=[&](Space t,bool dolu){auto yc=[](float y){return .56f+.20f*y/1.3f;};
   d.grid(CLOTH,64,20,[&](float u,float v){float q=u*tau,y=1.30f*v;V p={yc(y)*sinf(q),y,yc(y)*cosf(q)};bool bant=y>.34f&&y<.96f;return Vertex{t(p),bant?c:M,p};},false);
   if(!dolu)d.grid(CLOTH,64,8,[&](float u,float v){float q=u*tau,y=1.28f-.9f*v;V p={(yc(y)-.03f)*sinf(q),y,(yc(y)-.03f)*cosf(q)};return Vertex{t(p),c*.92f,p};},false);
   d.ring(CLOTH,t(0,1.30f,0),t.child({0,0,0},rx(-pi/2)).B,yc(1.3f),.05f,M2,56,12);d.ring(CLOTH,t(0,.03f,0),t.child({0,0,0},rx(-pi/2)).B,.56f,.04f,M2,56,10);
   if(dolu){pat(d,t.child({0,1.27f,0}),{.74f,.13f,.74f},c,1,0,48,1,PANE);
    float ac[6]={-.75f,-.35f,.02f,.42f,.80f,1.15f},uz[6]={.34f,.62f,.40f,.78f,.36f,.55f};for(int i=0;i<6;i++){float q=ac[i],y1=1.32f-uz[i];boru(d,t,{.78f*sinf(q),1.31f,.78f*cosf(q)},{(yc(y1)+.03f)*sinf(q),y1,(yc(y1)+.03f)*cosf(q)},.072f,c,.05f);pat(d,t.child({(yc(y1)+.04f)*sinf(q),y1,(yc(y1)+.04f)*cosf(q)}),{.095f,.12f,.08f},c,1,0,18,1,PANE);}}
   for(int j:{-1,1})pat(d,t.child({.76f*j,1.12f,0}),gray(.075f),M2,1,0,18,1);d.tube(CLOTH,40,8,[&](float u){float q=pi*u;return t(-.78f*cosf(q),1.12f+(dolu?.92f:-.70f)*sinf(q)*(dolu?1:.3f),dolu?-.35f*sinf(q):.78f*sinf(q));},M2,.028f,.028f);};
  if(ad[0]=='b'){kova({{0,0,0},ry(.2f)},true);return true;}
  if(ad[0]=='d'){kova({{-.55f,.74f,0},ry(-.28f)*rz(-1.50f)},false);leke({{1.25f,0,.22f},rx(0)},.95f,.62f,.09f);d.grid(PANE,24,24,[&](float u,float v){float w=(v-.5f)*2;V p={.62f+.55f*u,.44f*(1-u)*(1-u)*(1-.55f*(1-w*w))+.10f,.20f+w*(.50f+.10f*u)};return Vertex{p,c,p};},true);return true;}
  leke({{0,0,0},rx(0)},1.45f,.95f,.09f);   // gölet: ortada taç gibi sıçrama
  d.grid(PANE,120,26,[&](float u,float v){float q=u*tau,dis=powf(.5f+.5f*cosf(q*9),2.2f),h=.16f+(.62f+.16f*sinf(q*2+1))*dis,r=.52f+.10f*v+.34f*v*v*(.55f+.45f*dis);V p={r*sinf(q),.06f+h*v,r*.72f*cosf(q)};return Vertex{p,c*(1.f+.06f*v),p};},false);   // taç: dalgalı perde
  for(int i=0;i<9;i++){float q=tau*i/9,h=.78f+.16f*sinf(q*2+1),x=.96f;pat(d,{{x*sinf(q),.06f+h,x*.72f*cosf(q)},rx(0)},gray(.12f),c,1,0,22,1,PANE);float x2=1.10f+.12f*(i%3),y2=.95f+.28f*((i*4)%3)/2.f;pat(d,{{x2*sinf(q+.3f),y2,x2*.72f*cosf(q+.3f)},rx(0)},gray(.055f+.03f*(i%3)),c,1,0,20,1,PANE);}
  return true;}
 // Gökkuşağı (renk serisi, 2026-12-27): gokkusagi0 renksiz, gokkusagi1..6 dıştan içe ilk 1..6 renk geri gelmiş, gokkusagi hepsi (kırmızı, turuncu, sarı, yeşil, mavi, lacivert, mor)
 // Kâğıt gökkuşağı (1 Ocak "Sen de yap"): serit_gok1..7 yalnız yapıştırılmış ilk N kâğıt şerit (bulutsuz, beyaz yay yok); seritler: elde taşınan 7 renkli şerit demeti
 if(ad=="pamuk"){for(int i=0;i<7;i++){float q=tau*i/7;pat(d,{{.34f*cosf(q)*(i?1:0),.30f+.10f*(i%2),.22f*sinf(q)*(i?1:0)},rx(0)},gray(i?.24f:.32f),C(0xffffff),3+i,.012f,30,1);}return true;}   // pamuk topağı (kâğıt gökkuşağının bulutları)
 if(ad.rfind("serit_gok",0)==0||ad=="seritler"){V r[7]={C(0xf0383e),C(0xff8a24),C(0xffd23a),C(0x3fbf4a),C(0x35a8f0),C(0x2f4fc0),C(0x9a4fd8)};
  if(ad=="seritler"){for(int i=0;i<7;i++){Space t={{0,.55f,0},rz(-.5f+.16f*i)};kutu(d,t.child({0,.45f,.02f*i}),{.07f,.50f,.012f},r[i],.3f,PANE,20);}return true;}
  int k=ad.back()-'0';for(int i=0;i<k;i++){float R=1.86f-.2f*i;d.grid(PANE,80,2,[&](float u,float v){float q=pi*u,rr=R-.18f*v;return Vertex{V{-rr*cosf(q),.30f+rr*sinf(q),0},r[i],V{0,0,1}};},true);}return true;}
 if(ad.find("gokkusagi")==0){int k=ad=="gokkusagi"?7:ad.back()-'0';V r[7]={C(0xf0383e),C(0xff8a24),C(0xffd23a),C(0x3fbf4a),C(0x35a8f0),C(0x2f4fc0),C(0x9a4fd8)};
  for(int i=0;i<7;i++){float R=1.86f-.135f*i;V c=i<k?r[i]:i%2?C(0xe3e8f0):C(0xf3f6fb);d.tube(CLOTH,90,14,[&](float u){float q=pi*u;return V{-R*cosf(q),.30f+R*sinf(q),0};},c,.072f,.072f);}
  for(int j:{-1,1})for(int i=0;i<6;i++){float a_=tau*i/6;pat(d,{{1.45f*j+.42f*cosf(a_),.36f+.10f*(i%2),.16f+.26f*sinf(a_)},rx(0)},gray(i%2?.34f:.30f),C(0xffffff),2,.01f,30,1);}
  return true;}
 if(ad=="yuruyen_merdiven"){Space t={{0,0,0},ry(-.62f)};float k=frac(ph/tau);V gri=C(0x8f9ab5),koyu=C(0x4a5472),ray=C(0x39415c);int N=8;auto yol=[&](float s){return V{-1.75f+3.5f*s,.10f+2.25f*clamp((s-.12f)/.76f,0.f,1.f),0};};   // 3/4 açı, basamaklar görünür (2027-01-02)
  {V z=C(0xd9dfea),zk=C(0xb9c2d3);kutu(d,t.child({-2.45f,.05f,0}),{.75f,.05f,.75f},z,.05f,CLOTH);kutu(d,t.child({2.45f,1.20f,0}),{.75f,1.18f,.75f},zk,.04f,CLOTH);kutu(d,t.child({2.45f,2.40f,0}),{.76f,.04f,.76f},z,.05f,CLOTH);for(int j:{-1,1})kutu(d,t.child({-1.62f+3.24f*(j>0),j>0?2.46f:.11f,.72f}),{.10f,.02f,.02f},sari,.2f,CLOTH);}   // alt ve üst sahanlık (üst kat)
  for(int i=0;i<=N;i++){float s=(i+k)/(N+1);V p=yol(s);kutu(d,t.child({p.x,p.y*.5f+.02f,0}),{.215f,p.y*.5f+.03f,.52f},gri,.06f,CLOTH);kutu(d,t.child({p.x,p.y+.055f,0}),{.215f,.018f,.52f},koyu,.1f,CLOTH);kutu(d,t.child({p.x-.19f,p.y+.065f,0}),{.025f,.016f,.52f},sari,.2f,CLOTH);}
  for(int j:{-1,1}){for(int i=0;i<24;i++){float s=(i+.5f)/24;V p=yol(s);kutu(d,t.child({p.x,p.y+.17f,.60f*j}),{.085f,.20f,.03f},C(0x9fdcf0),.05f,CLOTH);}d.tube(CLOTH,60,12,[&](float u){V p=yol(u);return t(p.x,p.y+.40f,.60f*j);},ray,.065f,.065f);for(int e:{0,1}){V p=yol(e);pat(d,t.child({p.x,p.y+.30f,.60f*j}),{.14f,.15f,.06f},ray,1,0,20,1);}   // alçak korkuluk: binenler belden yukarı görünür (2027-01-02)
   d.tube(CLOTH,60,10,[&](float u){V p=yol(u);return t(p.x,max(.05f,p.y-.10f),.60f*j);},sari,.085f,.085f);}
  return true;}
 return false;}
