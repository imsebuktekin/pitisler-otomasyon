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
 if(ad=="karton_araba"){float y=.10f+.03f*sinf(ph*2)*(a.walk||a.run||a.joy);Space t={{0,y,0},ry(.35f)};kutu(d,t.child({0,.62f,0}),{1.22f,.34f,.62f},K,.10f,CLOTH);
  for(int j:{-1,1})kutu(d,t.child({-.18f,1.22f,.57f*j}),{.60f,.30f,.03f},K*1.04f,.12f,CLOTH);kutu(d,t.child({-.80f,1.22f,0}),{.03f,.30f,.58f},K*.95f,.12f,CLOTH);kutu(d,t.child({-.18f,1.54f,0}),{.68f,.04f,.66f},kirmizi,.12f,CLOTH);
  kutu(d,t.child({-.18f,1.22f,.60f}),{.40f,.17f,.015f},C(0xaee3f7),.2f,CLOTH);kutu(d,t.child({0,.62f,.63f}),{1.20f,.07f,.012f},kirmizi,.2f,CLOTH);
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
 if(ad=="yuruyen_merdiven"){Space t={{0,0,0},ry(-.30f)};float k=frac(ph/tau);V gri=C(0x8f9ab5),koyu=C(0x4a5472),ray=C(0x39415c);int N=8;auto yol=[&](float s){return V{-1.75f+3.5f*s,.10f+2.25f*clamp((s-.12f)/.76f,0.f,1.f),0};};
  for(int i=0;i<=N;i++){float s=(i+k)/(N+1);V p=yol(s);kutu(d,t.child({p.x,p.y*.5f+.02f,0}),{.215f,p.y*.5f+.03f,.52f},gri,.06f,CLOTH);kutu(d,t.child({p.x,p.y+.055f,0}),{.215f,.018f,.52f},koyu,.1f,CLOTH);kutu(d,t.child({p.x-.19f,p.y+.065f,0}),{.025f,.016f,.52f},sari,.2f,CLOTH);}
  for(int j:{-1,1}){for(int i=0;i<24;i++){float s=(i+.5f)/24;V p=yol(s);kutu(d,t.child({p.x,p.y+.30f,.60f*j}),{.085f,.42f,.03f},C(0x9fdcf0),.05f,CLOTH);}d.tube(CLOTH,60,12,[&](float u){V p=yol(u);return t(p.x,p.y+.76f,.60f*j);},ray,.065f,.065f);for(int e:{0,1}){V p=yol(e);pat(d,t.child({p.x,p.y+.60f,.60f*j}),{.14f,.17f,.06f},ray,1,0,20,1);}
   d.tube(CLOTH,60,10,[&](float u){V p=yol(u);return t(p.x,max(.05f,p.y-.10f),.60f*j);},C(0xff9a3a),.075f,.075f);}
  return true;}
 return false;}
