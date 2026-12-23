#pragma once
// Pitişler 3B motoru: ortak malzeme, ışık, yüz ve hareket parçaları.
// Çizim çekirdeği (atelier/studio/nib/lens.hpp): cpp-3d-styles #595, MIT, (c) 2026 petergpt and contributors.
#include "atelier.hpp"
#include <cstring>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
using std::string;
// Malzemeler: CLOTH = yumuşak oyuncak yüzeyi, PANE = parlak (göz, cam, boyalı metal), WOOD_ = tahta, FUR_ = tüylü, BRICK_ = tuğla
const int WOOD_=40,FUR_=41,BRICK_=42,GLOW_=43,STRAW_=44,GRASS_=45,TEN_=46,SAC_=47;
// Film modu (film.hpp): ışık rengi, gölge gücü, sis ve ön zemin; hareketsiz sprite çizimini etkilemez
inline bool FILM=false,YOLLU=false;inline float ONZ=5.2f,GOLGE=.4f,KENAR=1,SIS=0;inline V ANAHTAR={1,1,1},DOLGU={1,1,1},SISRENK={220,235,250};
inline V bol(V a,V b){return {a.x/b.x,a.y/b.y,a.z/b.z};}
const V wht=rgb(0xffffff),dark=rgb(0x2c1a1c),mouthc=rgb(0xa02b3e),tongue=rgb(0xf2768f),blush=rgb(0xff7f96);
// Hareket eğrileri (canlandırma ilkeleri): hazırlık (çömelme) → fırlama (uzama) → havada süzülme → iniş (basılma) → sönümlenen salınım.
// hop: yükseklik 0-1, sq: basılma(+), st: düşey hız (uzama ve gecikmeli parçalar için), blink: göz kapağı 0-1, look: bakış yönü, jest: el/pati jesti.
struct Act{string ad;float k=0,ph=0,hop=0,sq=0,st=0,bob=0,blink=0,look=0,jest=0;bool walk=0,run=0,joy=0,talk=0,sad=0,sleep=0,idle=0,dig=0,korku=0;};
inline float zipla(float k){k-=floorf(k);float u=(k-.20f)/.44f;return u>0&&u<1?4*u*(1-u):0;}
inline float basil(float k){k-=floorf(k);if(k<.20f)return s(0,.13f,k)*(1-s(.14f,.20f,k));if(k>.64f){float q=k-.64f;return exp(-q*9.f)*cosf(q*24.f)*s(0,.03f,q)*(1-s(.30f,.36f,q));}return 0;}
inline float hiz(float k){k-=floorf(k);float u=(k-.20f)/.44f;return u>0&&u<1?(1-2*u):0;}
inline float darbe(float k,float m,float w){float x=(k-m)/w;return fabsf(x)<1?.5f+.5f*cosf(pi*x):0;} // yumuşak tek vuruş
inline Act act(string a,float k){Act r;r.ad=a;r.k=k;r.ph=tau*k;float s1=sinf(r.ph);
 r.walk=a=="walk";r.run=a=="run";r.joy=a=="joy";r.talk=a=="talk"||a=="kapak";r.sad=a=="sad";r.sleep=a=="sleep";r.dig=a=="dig";r.idle=!(r.walk||r.run||r.joy||r.talk||r.sad||r.sleep||r.dig);
 if(r.joy){r.hop=zipla(k);r.sq=basil(k);r.st=hiz(k);}
 if(r.run){r.hop=.30f*powf(max(0.f,sinf(r.ph+.5f)),.8f);r.sq=.45f*powf(max(0.f,sinf(r.ph+.5f+pi)),2.f);r.st=.45f*cosf(r.ph+.5f);}
 if(r.walk){r.sq=.16f*cosf(r.ph*2);r.st=.12f*sinf(r.ph*2);}
 if(a=="drive"||a=="dig"||a.rfind("collect",0)==0)r.blink=darbe(k,.5f,.05f);
 else if(r.idle){r.blink=darbe(k,.30f,.045f)+darbe(k,.80f,.045f);r.look=s(.32f,.40f,k)*(1-s(.78f,.84f,k));}
 if(r.talk){r.blink=darbe(k,.62f,.07f);r.jest=s(.05f,.28f,k)*(1-s(.68f,.95f,k));r.sq=.10f*sinf(r.ph*2);}
 if(a=="kapak"){r.blink=0;r.jest=1;r.sq=-.25f;r.st=.25f;} // kapak pozu: açık ağız, kalkık pati, dik duruş
 if(r.sad)r.blink=.30f+.7f*darbe(k,.55f,.10f);
 if(a=="korku"){r.korku=1;r.idle=0;r.blink=0;r.look=0;r.sq=-.20f;r.st=.20f;} // kapak yüzü: şaşkın/korkmuş (iri göz, kalkık kaş, yuvarlak ağız)
 r.bob=r.walk?.045f*fabsf(cosf(r.ph)):(r.sleep?.02f:.010f)*s1;return r;}
// Kutupları kapalı küre ağı (stüdyodaki globe kutupta küçük delik bırakır; köşeli üslerde görünür olur)
template<class F>void kure(Stage&d,int mat,int nu,int nv,F gen){d.grid(mat,nu,nv,[&](float u,float v){float a=tau*u,b=(v-.5f)*pi,r=(v<=0||v>=1)?0.f:cosf(b);V q{r*sinf(a),v<=0?-1.f:v>=1?1.f:sinf(b),r*cosf(a)};return gen(q,u,v);},true);}
void pat(Stage&d,Space a,V size,V c,int seed=1,float rough=.010f,int n=36,float ex=.92f,int mat=CLOTH){
 kure(d,mat,n,n*2/3,[&](V q,float,float){V p={spow(q.x,ex),spow(q.y,ex),spow(q.z,ex)},uv=p*size;
  return Vertex{a(uv*(1+rough*noise(p*2.3f+X*(seed*.83f)))),c,uv};});}
// Köşeleri yuvarlatılmış kutu (araç gövdesi, ev): üs küçüldükçe köşeli
void kutu(Stage&d,Space a,V half,V c,float ex=.22f,int mat=PANE,int n=44){
 kure(d,mat,n,n,[&](V q,float,float){V p={spow(q.x,ex),spow(q.y,ex),spow(q.z,ex)};
  // küp yüzeyine yaklaştır
  V uv=p*half,N={spow(q.x,2-ex)/half.x,spow(q.y,2-ex)/half.y,spow(q.z,2-ex)/half.z};return Vertex{a(uv),c,uv,a.B*norm(N)};});}
void silindir(Stage&d,Space a,float r,float h,V c,int mat=PANE,int n=36,float r2=-1,float pah=.12f){ // eksen: yerel X
 if(r2<0)r2=r;float k=pah*r;
 float xs[6]={-h,-h,-h+k,h-k,h,h},rs[6]={.0001f,r-k,r,r2,r2-k,.0001f};
 for(int i=0;i<5;i++)d.grid(mat,n,1,[&](float u,float v){float x=mix(xs[i],xs[i+1],v),R=mix(rs[i],rs[i+1],v);V q={x,R*cosf(-u*tau),R*sinf(-u*tau)};return Vertex{a(q),c,q};},true);}
void boru(Stage&d,Space a,V p,V q,float r,V c,float r2=-1,int mat=CLOTH,V bow={0,0,0},int seg=14){
 d.tube(mat,seg,18,[&](float u){return a(mix(p,q,u)+bow*sinf(pi*u));},c,r,r2<0?r:r2);}
// Elipsoit yüzeyine oturan ağız: e merkez, r yarıçap; wid genişlik, y0 yükseklik, dep açıklık, egri gülümseme(+)/üzgün(-)
void agiz(Stage&d,Space e,V r,float wid,float y0,float dep,float egri,float kal=.013f,V ic=mouthc){
 auto Zz=[&](float x,float y,float o){return r.z*sqrtf(max(.01f,1-sq(x/r.x)-sq(y/r.y)))+o;};
 if(FILM)dep=max(dep,.004f);if(dep>.012f||FILM){d.grid(CLOTH,28,12,[&](float u,float v){float a=2*u-1,x=wid*a,y=y0+egri*a*a-dep*(1-a*a)*v;return Vertex{e(x,y,Zz(x,y,.030f)),ic,{x,y,0}};});
  if(dep>.07f||FILM)d.grid(CLOTH,20,8,[&](float u,float v){float a=2*u-1,x=wid*.55f*a,y=y0-dep*(.95f-.5f*(1-a*a)*(1-v));y=max(y,y0+egri*sq(x/wid)-dep*(1-sq(x/wid))*.94f);return Vertex{e(x,y,Zz(x,y,.036f)),tongue,{x,y,0}};});}
 d.tube(CLOTH,24,8,[&](float u){float a=2*u-1,x=wid*1.05f*a,y=y0+egri*1.08f*a*a;return e(x,y,Zz(x,y,.032f));},dark,kal);}
// Göz: kapalı ise kavis; açık ise beyaz + iris + bebek + iki parlama
inline float IRISK=1; // iris büyüklüğü (aile: 1,17)
void goz(Stage&d,Space eye,float k,int j,Act a,V iris,bool kapali,float bak=0){
 if(FILM){float ac=kapali?.03f:1-.92f*a.blink,kp=kapali?1:.02f,y=a.sleep?-1:1;d.tube(CLOTH,16,8,[&](float u){return eye((u-.5f)*.24f*k,(y*.07f*sinf(pi*u)-.02f*y)*k,(kapali?.055f:-.05f)*k);},dark,.021f*k*kp);eye=eye.child({0,-.03f*(1-ac)*k,kapali?-.09f*k:0},M{X,Y*ac,Z});kapali=false;a.blink=0;}
 if(a.blink>.82f)kapali=true;else if(a.blink>0)eye=eye.child({0,-.05f*a.blink*k,0},M{X,Y*(1-.80f*a.blink),Z}); // kapak iniyor
 bak+=.026f*a.look;if(a.korku){k*=1.20f;eye.p=eye(0,.012f,0);}
 if(kapali){float y=a.sleep?-1:1;d.tube(CLOTH,16,8,[&](float u){return eye((u-.5f)*.24f*k,(y*.07f*sinf(pi*u)-.02f*y)*k,.055f*k);},dark,.021f*k);return;}
 pat(d,eye,V{.128f,.158f,.06f}*k,wht,1,0,30,1,PANE);const float IRISK=::IRISK*(a.korku?.74f:1);float ox=(-.012f*j+bak)*k,oy=(a.sad?-.03f:-.005f)*k;
 pat(d,eye.child({ox,oy,.032f*k}),V{.096f*IRISK,.120f*IRISK,.042f}*k,iris,1,0,28,1,PANE);
 pat(d,eye.child({ox,oy,.050f*k}),V{.066f*IRISK,.086f*IRISK,.032f}*k,dark,1,0,24,1,PANE);
 pat(d,eye.child({.022f*k,.045f*k,.076f*k}),V{.028f,.032f,.012f}*k,wht,1,0,14,1,PANE);
 pat(d,eye.child({-.04f*k,-.045f*k,.072f*k}),V{.014f,.016f,.01f}*k,wht,1,0,10,1,PANE);}
void kas(Stage&d,Space e,int j,Act a,V c,float k=1){float ic=a.sad||a.korku?.06f:0;if(a.korku)e=e.child({0,.075f*k,0}); // üzgünken iç uçlar kalkar
 d.tube(CLOTH,12,8,[&](float u){float x=(u-.5f)*.17f;return e(x*k,(.03f*sinf(pi*u)-ic*(j*x)/.085f*.6f+(a.joy?.04f*a.hop:0))*k,.01f);},c,.020f*k);}
bool gozKapali(const Act&a,int,int){return a.sleep||(a.joy&&a.hop>.30f);}
float agizAcik(const Act&a){return a.ad=="kapak"?.17f:a.korku?.21f:a.talk?.015f+.145f*fabsf(sinf(a.ph*2.5f))*(.70f+.30f*cosf(a.ph*2)):a.joy?.09f+.09f*a.hop:a.run?.12f:a.sad||a.sleep?0:.07f;}
// Alev, ışık gibi kendinden parlak yüzeyler: GLOW_
V Stage::material(int m,V p,V n,V v,V c,V uv,int x,int y,float z){
 if(m==GLOW_)return c*(.86f+.14f*sat(dot(n,v)));
 if(dot(n,v)<0)n=-n;
 float e=dot(n,v),g=dot(n,lamp),sh=shade(p,n),occ=ao(x,y,n,z),l=s(-.62f,1,g),shadow=1-GOLGE+GOLGE*sh;
 V base=V{.62f,.56f,.60f}*DOLGU+V{.60f,.60f,.55f}*ANAHTAR*(l*shadow);base+=V{.06f,.065f,.09f}*(.5f+.48f*n.y);
 float grit=1;
 if(m==CLOTH)grit=1+.028f*noise(uv*V{60,70,52})+.03f*noise(uv*9);
 else if(m==FUR_){float a=noise(uv*V{26,90,26}+V{0,noise(uv*7)*2,0});grit=1+.085f*a+.05f*noise(uv*V{70,160,70});}
 else if(m==WOOD_){float t=uv.x*1.7f+uv.z*2.3f;float rr=sinf(uv.y*46+3.2f*noise(V{t,uv.y*3,2}));grit=.95f+.07f*rr+.05f*noise(uv*V{9,60,9});}
 else if(m==SAC_){float a=noise(uv*V{95,95,5});grit=1+.13f*a+.06f*noise(uv*V{210,210,9});}
 else if(m==TEN_)base=base*V{.965f,.945f,.93f}+V{.085f,.018f,0}*(1-l*shadow);   // ten: gölgede sıcak kalır
 else if(m==STRAW_)grit=1+.16f*noise(uv*V{70,7,70})+.08f*noise(uv*V{140,18,140});
 else if(m==GRASS_)grit=1+.10f*noise(p*V{9,9,9})+.09f*noise(p*V{34,34,34})+.10f*noise(p*1.1f);
 else if(m==BRICK_){float h=uv.y*9;int r=int(floorf(h+100));float w=(fabsf(n.x)>.9f?uv.z:uv.x)*4.2f+(r&1)*.5f;float fx=fabsf(frac(w+100)-.5f),fy=fabsf(frac(h+100)-.5f);
   float harc=max(s(.44f,.48f,fx),s(.39f,.45f,fy));c=mix(c*(1+.10f*noise(V{floorf(w+100),float(r),3}*1.7f)),rgb(0xf0dcc8),harc);}
 V q=c*base*grit+V{30,30,38}*ANAHTAR*(KENAR*pow4(1-e))*(m==GRASS_?.3f:1);float gl=pow8(sat(dot(n,norm(v+lamp))));q+=gray(m==PANE?120*gl*gl*gl+16*gl:m==GRASS_?2*gl:18*gl)*shadow;
 if(m==SAC_){float b=sat(dot(n,norm(v+lamp+Y*.35f)));q+=(c*.45f+V{40,34,26})*(.62f*pow8(b)*b*b*(.75f+.9f*noise(uv*V{70,70,4})))*shadow;}
 q=q*(.42f+.58f*occ);if(SIS>0)q=mix(q,SISRENK,SIS*s(10.f,30.f,z));return q;}
