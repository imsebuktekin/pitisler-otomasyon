#pragma once
// FİLM MODU: gerçek 3B sahnede kamera, ışık, netlik ve oyuncular. Kareleri engine/yonetmen.js tarif eder, burası yalnız çizer.
// Kare: F <sahne> <dik> <isik> <sn> <kay> | göz xyz | hedef xyz | gen(hedefteki genişlik) | net xyz | diyafram | yatış | sahnedeki toz | oyuncu sayısı
// Oyuncu: <model> <hareket> <faz> <hareket2> <faz2> <karışım 0-1> <x y z> <dönüş> <ölçek> <öne eğim> <yana eğim> <kare> <esneme> <gecikme>   (esneme: + uzar, - basılır; gecikme: üst beden geride kalır)
#include <chrono>
#include "canli.hpp"
struct Isik{V yon,anahtar,dolgu,g[4],gunesRenk,sis;float sisK,golge,pozlama,yildiz,bulut;V gunes;};
inline Isik ISIK_;inline float SN=0;
Isik isikSec(const string&a){auto C=[](unsigned x){return rgb(x);};
 if(a=="gunbatimi")return {{-.80f,.50f,.55f},{1.42f,.98f,.62f},{.86f,.76f,.98f},{C(0xffd596),C(0xffab86),C(0xd985bd),C(0x7566c4)},C(0xfff0b4),C(0xffbe96),.55f,.62f,1.02f,0,.75f,norm({-.42f,.13f,-1})};
 if(a=="gece")return {{.55f,.80f,.55f},{.80f,.88f,1.16f},{.60f,.62f,.86f},{C(0x6d6ac0),C(0x3f418f),C(0x252a6c),C(0x121743)},C(0xf4f2ff),C(0x3f4590),.62f,.55f,1.0f,1,.25f,norm({.42f,.34f,-1})};
 if(a=="sabah")return {{-.75f,.62f,.60f},{1.22f,1.04f,.80f},{.95f,.96f,1.06f},{C(0xfff0cf),C(0xffe0ba),C(0xbfe3f4),C(0x79c0f0)},C(0xfffbe0),C(0xfff0d6),.62f,.55f,1.02f,0,.85f,norm({-.35f,.16f,-1})};
 if(a=="masal")return {{-.60f,.80f,.62f},{1.12f,1.0f,.96f},{.98f,.94f,1.08f},{C(0xffeec8),C(0xffd9e6),C(0xe5bdf0),C(0xa996f2)},C(0xfff6dc),C(0xf6d9f0),.55f,.5f,1.03f,.35f,.8f,norm({.36f,.2f,-1})};
 if(a=="kis")return {{-.55f,.75f,.65f},{.92f,.92f,1.0f},{.80f,.86f,1.02f},{C(0xf4f8ff),C(0xdbe8fd),C(0xb2d0f8),C(0x83b1ee)},C(0xffffff),C(0xe4eefc),.6f,.45f,1.0f,0,.9f,norm({.4f,.25f,-1})};
 if(a=="uzay")return {{-.55f,.75f,.65f},{1.05f,1.0f,1.18f},{.72f,.70f,1.05f},{C(0x5a3f9e),C(0x37287f),C(0x1c195b),C(0x0b0a2e)},C(0xbfd4ff),C(0x3a2a86),.35f,.55f,1.02f,2,0,norm({.4f,.5f,-1})};
 return {{-.58f,.90f,.62f},{1.12f,1.02f,.86f},{.86f,.90f,1.02f},{C(0xe6f5fa),C(0xa9ddfb),C(0x62b9f6),C(0x2f8fe8)},C(0xfffbe2),C(0xbfe2fa),.40f,.58f,1.01f,0,1,norm({.46f,.30f,-1})};}
V gokIsini(Stage&d,float x,float y){const Isik&I=ISIK_;V r=norm(d.cam.axes*V{(x-.5f*d.rw)/d.cam.focal,-(y-.5f*d.rh)/d.cam.focal,-1});
 float e=sat(r.y/.62f),u=powf(e,.72f)*3;int i=min(2,int(u));V c=mix(I.g[i],I.g[i+1],smooth(u-i));
 float g=max(0.f,dot(r,I.gunes));c=mix(c,I.gunesRenk,.55f*powf(g,14.f));c+=I.gunesRenk*(.30f*powf(g,90.f));float disk=s(.99905f,.99935f,g);c=mix(c,I.gunesRenk*1.12f,disk);
 if(I.yildiz>0&&r.y>.02f){V q=r*95.f;int a=floorf(q.x),b=floorf(q.y),k=floorf(q.z);uint32_t h=hash32(a*HX+b*HY+k*HZ);if(rnd(h)<.030f*I.yildiz){V m={a+.3f+.4f*rnd(h+1),b+.3f+.4f*rnd(h+2),k+.3f+.4f*rnd(h+3)};float w=.55f+.45f*sinf(SN*(1+2*rnd(h+5))+6*rnd(h+4));c+=V{235,235,255}*(w*bell(len(q-m)*(4.5f+3*rnd(h+6))));}}
 if(I.bulut>0&&r.y>.015f){V q={r.x/(r.y+.30f)*2.0f+SN*.018f,r.y*5.2f,3.f};float n=noise(q)*.62f+noise(q*2.1f+gray(5))*.30f+noise(q*4.3f+gray(9))*.14f;float k=s(.10f,.27f,n)*s(.02f,.10f,r.y)*(1-s(.55f,.8f,r.y))*I.bulut;
  float ust=noise(q+V{-.10f,.16f,0})*.62f+noise(q*2.1f+gray(5)+V{-.2f,.3f,0})*.30f;V bc=mix(mix(I.g[1],I.gunesRenk,.55f)*1.02f,V{250,250,252}*mix(V{1,1,1},I.anahtar,.45f),sat(.62f+1.6f*(n-ust)));if(I.yildiz>=1)bc=I.g[0]*1.1f;c=mix(c,bc,.38f*k);}
 return c;}
struct Oyuncu{string m,h,h2;float f,f2,kar;V p;float don,olc,on,yan;int kare;float es,gec;};
struct Onbellek{string ad;vector<Vertex> v;vector<Face> f;vector<char> ruz;vector<Canli> cim;};
int filmCek(int W,int H){FILM=true;ONZ=15.f;KENAR=1.7f;Stage d('b',W,H);d.birlestir=true;Onbellek B;string tag;int kareNo=0;
 while(cin>>tag){if(tag!="F")return 4;string sahne,isik;int dik,n;float kay,gen,diy,roll,toz;V goz,hed,net;
  cin>>sahne>>dik>>isik>>SN>>kay>>goz.x>>goz.y>>goz.z>>hed.x>>hed.y>>hed.z>>gen>>net.x>>net.y>>net.z>>diy>>roll>>toz>>n;vector<Oyuncu> O(n);
  for(auto&o:O)cin>>o.m>>o.h>>o.f>>o.h2>>o.f2>>o.kar>>o.p.x>>o.p.y>>o.p.z>>o.don>>o.olc>>o.on>>o.yan>>o.kare>>o.es>>o.gec;
  ISIK_=isikSec(isik);bool ic=sahne=="home"||sahne=="mutfak",yolVar=sahne=="road"||sahne=="sehir";
  if(ic&&isik=="gunduz"){ISIK_.sisK=0;}ANAHTAR=ISIK_.anahtar;DOLGU=ISIK_.dolgu;GOLGE=ISIK_.golge;SIS=ic?0:ISIK_.sisK;SISRENK=ISIK_.sis;
  string ad=sahne+(dik?"/":"");if(B.ad!=ad){d.verts.clear();d.faces.clear();YOLLU=yolVar;if(!sahneCiz(d,sahne,dik)){fprintf(stderr,"bilinmeyen sahne: %s\n",sahne.c_str());return 3;}
   if(yolVar)for(int i=-9;i<9;i++)kutu(d,{{i*17.f/9+.9f,.093f,-3.7f}},{.48f,.006f,.075f},wht,.12f,CLOTH,10); // orta çizgi
   B={ad,d.verts,d.faces,vector<char>(d.verts.size(),0)};for(auto&f:B.f)if(f.m==GRASS_)for(int i:{f.a,f.b,f.c})if(B.v[i].p.y>.35f&&B.v[i].p.z>-10.5f)B.ruz[i]=YAPRAK;
   if(sahne=="sea"||sahne=="deniz")for(int i=0;i<121*91;i++)B.ruz[i]=SU;   // ilk ağ denizdir
   else if(!ic&&B.f[0].m==GRASS_){V c=B.v[0].col;cimenSerp(d,rgb(0x8ad65a)*.35f+c*.65f,yolVar,dik,B.cim);int e=B.v.size();B.v=d.verts;B.f=d.faces;B.ruz.resize(B.v.size(),CIM);(void)e;}}
  d.frame=kareNo++;d.verts.clear();d.faces.clear();
  // Dünya şeridi: araç hep gidiyorsa sahne 17 birimlik döşemelerle altından akar
  vector<V> ayak;for(auto&o:O)if(o.p.y<.3f&&o.olc>.05f)ayak.push_back({o.p.x,.30f+.30f*o.olc,o.p.z});size_t cb=B.v.size()-B.cim.size();
  float k0=fmodf(kay,17.f);vector<float> T={0.f};if(kay>0)T={-k0,17-k0,34-k0,-17-k0};
  for(float ox:T){if(kay>0&&fabsf(ox-hed.x)>27)continue;int b=d.verts.size();for(size_t i=0;i<B.v.size();i++){Vertex q=B.v[i];if(B.ruz[i]==SU)suKipir(q,SN);else if(B.ruz[i]==CIM)cimenKipir(q,B.cim[i-cb],SN,kay>0?vector<V>{}:ayak);else if(B.ruz[i]){float a=.016f*(q.p.y-.35f);q.p.x+=a*(sinf(SN*1.5f+q.p.x*.6f+q.p.z)+.4f*sinf(SN*3.1f+q.p.x*2));}q.p.x+=ox;d.verts.push_back(q);}
   for(auto f:B.f)d.faces.push_back({f.a+b,f.b+b,f.c+b,f.m});}
  // Üç boyutlu bulutlar: gökyüzü geçişlerinde kamera aralarından bakar; ortası başlık için boş kalır
  if(ISIK_.bulut>.2f&&!ic){static const float Q[11][4]={{-9.5f,6.6f,-15,1.7f},{8.8f,7.4f,-16,1.9f},{1.5f,8.8f,-19,1.4f},{-13.f,10.5f,-17,2.2f},{13.5f,12.f,-16,2.3f},{-7.8f,13.6f,-13,1.7f},{9.4f,15.6f,-13,1.8f},{-11.f,18.f,-11,2.0f},{12.f,20.f,-10,2.0f},{-3.f,22.f,-10,1.6f},{4.f,11.6f,-20,1.2f}};
   float sis=SIS;for(int i=0;i<11;i++){float x=Q[i][0]*(dik?.55f:1.f)+.10f*SN*(.6f+.2f*(i%3));int v0=d.verts.size();bulut(d,{{0,0,0},M{}},1.f);for(size_t j=v0;j<d.verts.size();j++){auto&q=d.verts[j];q.p=V{x,Q[i][1]+.12f*sinf(SN*.5f+i),Q[i][2]}+q.p*(Q[i][3]*(dik?.75f:1.f));q.col=mix(q.col,ISIK_.g[1]*1.03f,ISIK_.yildiz>=1?.75f:.12f);}}}
  canlilar(d,sahne,isik,SN,hed,gen,dik,mix(ISIK_.g[2]*.42f,V{70,74,104},.5f));
  for(auto&o:O){int v0=d.verts.size(),f0=d.faces.size();bool arac=false,esya=false;OTUR=false;string mo=o.m;{size_t q=mo.rfind("_o");if(q!=string::npos&&q+2<mo.size()&&isdigit(mo[q+2])){OTUR=true;KEMER=atoi(mo.c_str()+q+2)/100.f;mo=mo.substr(0,q);}TUT=mo.size()>2&&mo.substr(mo.size()-2)=="_t";if(TUT)mo.resize(mo.size()-2);}
   auto ciz=[&](const string&h,float f){Act a=act(h,f);if(!insanCiz(d,mo,a)&&!hayvanCiz(d,mo,a,o.kare,30)){arac=true;if(!aracCiz(d,mo,a,o.kare,30))fprintf(stderr,"bilinmeyen model: %s\n",o.m.c_str());}};
   ciz(o.h,o.f);if(o.kar<.999f&&o.h2!=o.h){vector<Vertex> A(d.verts.begin()+v0,d.verts.end());vector<Face> F(d.faces.begin()+f0,d.faces.end());d.verts.resize(v0);d.faces.resize(f0);ciz(o.h2,o.f2);float k=smooth(o.kar);
    if(d.verts.size()-v0==A.size())for(size_t i=0;i<A.size();i++){auto&q=d.verts[v0+i];q.p=mix(q.p,A[i].p,k);q.n=mix(q.n,A[i].n,k);q.col=mix(q.col,A[i].col,k);}
    else if(k>=.5f){d.verts.resize(v0);d.faces.resize(f0);for(auto&q:A)d.verts.push_back(q);for(auto&f:F)d.faces.push_back(f);}}
   M R=ry(o.don)*rx(o.on)*rz(o.yan);float en=1/sqrtf(max(.4f,1+o.es));for(size_t i=v0;i<d.verts.size();i++){auto&q=d.verts[i];if(o.es!=0||o.gec!=0){q.p={q.p.x*en,q.p.y*(1+o.es),q.p.z*en};q.p.z-=o.gec*q.p.y*fabsf(q.p.y)*.30f;}q.p=o.p+R*(q.p*o.olc);q.n=R*q.n;}}
  // Havada süzülen ışık tozu / polen / kar: derinlik ve netlik hissi
  if(toz!=0){bool kar=toz<0;int m=int(fabsf(toz));V c=kar?V{255,255,255}:ISIK_.yildiz>=1?rgb(0xfff08a):mix(ISIK_.gunesRenk,rgb(0xffffff),.3f)*1.05f;for(int i=0;i<m;i++){float a=rnd(i*7+1),b=rnd(i*7+2),e=rnd(i*7+3),w=rnd(i*7+4);
   V p={hed.x+(a-.5f)*gen*2.2f+.3f*sinf(SN*(.4f+w)+i),kar?5.5f*(1-frac(b+SN*(.10f+.06f*w))):.3f+3.2f*b+.22f*sinf(SN*(.5f+.6f*w)+i*2.f),mix(hed.z-5,min(goz.z-1.2f,hed.z+3.5f),e)};float r=(kar?.028f:.013f)*(.6f+w)*(kar?1:.55f+.45f*sinf(SN*1.7f+i*1.9f));pat(d,{p},gray(max(.002f,r)),c,1,0,10,1,GLOW_);}}
  d.view(goz,hed,gen*(H>W?float(H)/W*W/H:1.f),net,diy,roll);d.sun(ISIK_.yon,hed+V{0,.4f,-.12f*gen},min(26.f,max(7.f,gen*2.4f)));
  d.keep=.55f;d.softness=.22f;d.aoStrength=.85f;d.grain=.5f;d.vignette=.34f;d.exposure=ISIK_.pozlama;d.bloom=0;d.fogAmount=0;
  auto z0=chrono::steady_clock::now();auto olc=[&](const char*a){if(getenv("OLC")){auto z1=chrono::steady_clock::now();fprintf(stderr,"%s %.0fms  ",a,chrono::duration<double,milli>(z1-z0).count());z0=z1;}};d.raster<true>();olc("golge");d.raster<false>();olc("raster");d.resolve();olc("boya");isikOlay(d,ISIK_.gunes,ISIK_.gunesRenk,ic||ISIK_.yildiz>1?0:isik=="gunbatimi"?.62f:isik=="sabah"?.36f:isik=="gece"?.30f:.26f,isik=="kis"?.06f:isik=="gece"?.34f:isik=="sabah"?.13f:.20f);olc("isilti");d.print();fflush(stdout);olc("yaz");}
 return 0;}
