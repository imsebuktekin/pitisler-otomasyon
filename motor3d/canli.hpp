#pragma once
// CANLI DOĞA VE IŞIK. Fikirler three.js'ten (MIT, https://github.com/mrdoob/three.js): yüzeye örnekleme (MeshSurfaceSampler), örneklenmiş çimen,
// hareketli su, merkezden yayılan ışık demeti (radialBlur), eşikli çok katmanlı parlama (UnrealBloom). Kod bu motor için yeniden yazıldı.
#include "sahne.hpp"
enum Kipir:char{SABIT=0,YAPRAK=1,CIM=2,SU=3};
struct Canli{V kok;float boy;};                                    // çimen köşesi: dibi ve ucuna göre 0-1 yüksekliği
inline float zeminY(float x,float z){return .05f*noise(V{x*.35f,0,z*.35f})*s(3.f,-3.f,z);}
// Çimen tutamları: öbek öbek, yolu ve sahnedeki evi atlar. Normal yukarı bakar: zeminle aynı ışığı alır, kirli leke yapmaz.
void cimenSerp(Stage&d,V renk,bool yolVar,bool dik,vector<Canli>&K){int v0=d.verts.size();float adim=.30f;
 for(int j=0;j<44;j++)for(int i=-24;i<=24;i++){uint32_t h=hash32(uint32_t(i+100)*HX+uint32_t(j)*HY);float x=(i+rnd(h))*adim*(1+.018f*j),z=3.6f-(j+rnd(h+1))*adim;
  if(yolVar&&z<-1.25f)continue;if(fabsf(x)>(dik?5.f:9.f))continue;float obek=noise(V{x*.75f,3,z*.75f});if(rnd(h+2)>.16f+.95f*max(0.f,obek))continue;
  int n=3+int(3*rnd(h+3));float y=zeminY(x,z)-.01f,B=(.085f+.075f*rnd(h+4))*(1+.5f*max(0.f,obek));
  for(int b=0;b<n;b++){float a=rnd(h+10+b)*tau,e=.35f+.5f*rnd(h+20+b),hh=B*(.7f+.6f*rnd(h+30+b));V kok={x+.055f*cosf(a*3+b),y,z+.045f*sinf(a*2+b)},yat=V{cosf(a),0,.5f*sinf(a)}*(hh*e),en={.012f+.006f*rnd(h+40+b),0,0};
   V c0=renk*.90f,c1=renk*V{1.10f,1.07f,.95f};int k=d.verts.size();V N=norm(V{.12f*cosf(a),1,.25f});
   auto ek=[&](V p,V c,float t){d.verts.push_back({p,c,p,N});K.push_back({kok,t});};
   ek(kok-en,c0,0);ek(kok+en,c0,0);V o=kok+yat*.35f+Y*(hh*.62f);ek(o-en*.75f,mix(c0,c1,.6f),.55f);ek(o+en*.75f,mix(c0,c1,.6f),.55f);ek(kok+yat+Y*hh,c1,1);
   d.faces.push_back({k,k+1,k+2,GRASS_});d.faces.push_back({k+1,k+3,k+2,GRASS_});d.faces.push_back({k+2,k+3,k+4,GRASS_});}}
 (void)v0;}
// Rüzgâr dalga dalga gelir; oyuncunun ayağı çimeni yana iter
inline void cimenKipir(Vertex&q,const Canli&k,float t,const vector<V>&ayak){float w=k.boy*k.boy,r=.5f+.5f*sinf(t*1.1f-k.kok.x*.55f+k.kok.z*.3f);q.p.x+=w*(.030f*r+.012f*sinf(t*4.2f+k.kok.x*7+k.kok.z*5));
 for(const V&a:ayak){float dx=k.kok.x-a.x,dz=k.kok.z-a.z,u=(dx*dx+dz*dz)/sq(a.y);if(u<1){float g=(1-u)*k.boy;q.p.x+=.10f*g*(dx>0?1:-1);q.p.y-=.5f*g*(q.p.y-k.kok.y);}}}
// Su: üç yönlü dalga toplamı, normali türevden; tepeler açık renk
inline void suKipir(Vertex&q,float t){float x=q.uv.x,z=q.uv.z,g=s(-.9f,-4.f,z),y=0,nx=0,nz=0;static const float D[4][5]={{1.1f,.5f,.060f,1.3f,0},{-.7f,1.5f,.045f,1.7f,2},{2.3f,1.9f,.022f,2.6f,1},{3.7f,-1.2f,.012f,3.3f,4}};
 for(auto&a:D){float f=a[0]*x+a[1]*z+a[3]*t+a[4];y+=a[2]*sinf(f);nx-=a[2]*a[0]*cosf(f);nz-=a[2]*a[1]*cosf(f);}q.p.y=y*g-.05f*(1-g);q.n=norm(V{nx*g*1.6f,1,nz*g*1.6f});q.col=q.col*(1+1.3f*y*g)+V{190,205,205}*(.55f*s(.085f,.13f,y)*g);}
// Kelebek, kuş sürüsü, düşen yaprak
inline void kanat(Stage&d,V p,M R,float en,float boy,float ac,V c){for(int j:{-1,1}){M K=R*rz(j*ac);int k=d.verts.size();V n=K*Y;auto e=[&](float x,float z,V cc){d.verts.push_back({p+K*V{j*x,0,z},cc,{x,0,z},n});};
  V k2=mix(c,wht,.35f);e(0,.25f*boy,c);e(.55f*en,.95f*boy,k2);e(en,.55f*boy,c);e(.75f*en,-.05f*boy,k2);e(.62f*en,-.75f*boy,c);e(.12f*en,-.45f*boy,k2);for(int i=1;i<5;i++)d.faces.push_back({k,k+i,k+i+1,GLOW_});}}
void canlilar(Stage&d,const string&sahne,const string&isik,float t,V hed,float gen,bool dik,V kus){bool gece=isik=="gece"||isik=="uzay",kir=sahne=="park"||sahne=="farm"||sahne=="orman"||sahne=="ciftlik"||sahne=="road"||sahne=="yol";
 V R[4]={rgb(0xff8fb3),rgb(0xffb03a),rgb(0x6fb7ff),rgb(0xc08bff)};
 if(kir&&!gece)for(int i=0;i<4;i++){float u=t*(.33f+.05f*i)+i*2.1f;V p={(i-1.5f)*(dik?1.3f:2.5f)+1.1f*sinf(u)+.35f*sinf(u*2.7f),.85f+.30f*i*.5f+.28f*sinf(u*1.9f+i)+.05f*sinf(t*9+i),-1.5f-.45f*i+.5f*cosf(u*1.3f)};
   float yon=atan2f(1.1f*cosf(u)+.94f*cosf(u*2.7f),-.65f*sinf(u*1.3f));M B=ry(yon)*rx(-.55f);kanat(d,p,B,.185f,.165f,.25f+.95f*fabsf(sinf(t*(8.5f+i)+i)),R[i]);boru(d,{p,B},{0,0,-.11f},{0,.015f,.13f},.017f,dark,-1,CLOTH,{0,0,0},4);}
 if(!gece&&sahne!="home"&&sahne!="mutfak"){float u=frac(t/46.f+.22f);for(int i=0;i<5;i++){int y=(i+1)/2,j=i&1?1:-1;V p={-15+30*u-.75f*y,6.1f+.5f*sinf(t*.4f)+.28f*j*y+.07f*sinf(t*2+i),-15.f-.5f*i};kanat(d,p,ry(pi/2)*rz(0),.40f,.13f,.18f+.5f*sinf(t*6.5f+i*.9f),kus);}}
 if((sahne=="orman"||isik=="gunbatimi")&&kir)for(int i=0;i<16;i++){float h=rnd(i*5+1),q=frac(t*(.075f+.03f*h)+rnd(i*5+2)),x=hed.x+(rnd(i*5+3)-.5f)*max(5.f,gen*1.4f)+.45f*sinf(t*1.3f+i),z=-.6f-3.6f*rnd(i*5+4);V p={x,.02f+4.6f*(1-q),z};M B=ry(t*1.4f+i)*rx(sinf(t*2.1f+i)*1.1f)*rz(.4f*cosf(t*1.7f+i));
   V c=i%3==0?rgb(0xf2a03c):i%3==1?rgb(0xe8c84a):rgb(0x9ccc4e);kanat(d,p,B,.045f,.095f,.18f,c);}}
// Işık demetleri + çok katmanlı parlama (çeyrek çözünürlükte)
void isikOlay(Stage&d,V gunes,V renk,float demet,float parla){int k=4,w=d.w/k,h=d.h/k;static vector<V>A,B,T;A.assign(w*h,{});T.resize(w*h);
 auto kare=[&](int x,int y)->V{return d.image[min(d.h-1,y*k+1)*d.w+min(d.w-1,x*k+1)];};
 if(demet>0){V g=d.cam.axes.inv(gunes);if(g.z<-.15f){float sx=(.5f*d.rw+d.cam.focal*g.x/-g.z)/(d.ss*k),sy=(.5f*d.rh-d.cam.focal*g.y/-g.z)/(d.ss*k);
   float uz=hypotf(sx/w-.5f,sy/h-.5f),guc=demet*(1-s(.7f,1.5f,uz));if(guc>.01f){static vector<float>G,Q;G.resize(w*h);Q.resize(w*h);for(int y=0;y<h;y++)for(int x=0;x<w;x++){float r=hypotf(x-sx,(y-sy))/h;G[y*w+x]=d.depths[min(d.h-1,y*k+1)*d.w+min(d.w-1,x*k+1)].z>=900?expf(-2.2f*r*r):0;}
    const int N=36;for(int y=0;y<h;y++)for(int x=0;x<w;x++){float dx=(sx-x)*.92f/N,dy=(sy-y)*.92f/N,px=x+dx*rnd(x*HX+y*HY),py=y+dy*rnd(x*HX+y*HY),a=0,ag=1,tp=0;for(int i=0;i<N;i++){int ix=px,iy=py;if(px>=0&&py>=0&&ix<w&&iy<h)a+=G[iy*w+ix]*ag;tp+=ag;ag*=.965f;px+=dx;py+=dy;}Q[y*w+x]=a/tp;}
    for(int y=0;y<h;y++)for(int x=0;x<w;x++){float a=0,n=0;for(int j=-2;j<=2;j++)for(int i=-2;i<=2;i++){int xx=clamp(x+i,0,w-1),yy=clamp(y+j,0,h-1);a+=Q[yy*w+xx];n++;}G[y*w+x]=a/n*guc;}
    for(int y=0;y<d.h;y++)for(int x=0;x<d.w;x++){float fx=min(w-1.001f,max(0.f,(x-1.f)/k)),fy=min(h-1.001f,max(0.f,(y-1.f)/k));int a=fx,b=fy;fx-=a;fy-=b;float q=mix(mix(G[b*w+a],G[b*w+a+1],fx),mix(G[(b+1)*w+a],G[(b+1)*w+a+1],fx),fy);V&c=d.image[y*d.w+x];c+=(renk-c*.55f)*q;}}}}
 if(parla>0){for(int y=0;y<h;y++)for(int x=0;x<w;x++){V c=kare(x,y);float l=.3f*c.x+.59f*c.y+.11f*c.z;bool gok=d.depths[min(d.h-1,y*k+1)*d.w+min(d.w-1,x*k+1)].z>=900;A[y*w+x]=c*(s(212,252,l)*(gok?.35f:1.f));}
  static vector<V>Top;Top.assign(w*h,{});float ag[3]={.5f,.32f,.18f};int R[3]={max(1,h/90),max(2,h/34),max(3,h/13)};
  for(int kat=0;kat<3;kat++){int r=R[kat];B=A;for(int tur=0;tur<2;tur++){for(int y=0;y<h;y++){V a{};for(int i=-r;i<=r;i++)a+=B[y*w+clamp(i,0,w-1)];for(int x=0;x<w;x++){T[y*w+x]=a/(2*r+1);a+=B[y*w+min(w-1,x+r+1)]-B[y*w+max(0,x-r)];}}
     for(int x=0;x<w;x++){V a{};for(int i=-r;i<=r;i++)a+=T[clamp(i,0,h-1)*w+x];for(int y=0;y<h;y++){B[y*w+x]=a/(2*r+1);a+=T[min(h-1,y+r+1)*w+x]-T[max(0,y-r)*w+x];}}}
   for(int i=0;i<w*h;i++)Top[i]+=B[i]*(ag[kat]*parla);}
  for(int y=0;y<d.h;y++)for(int x=0;x<d.w;x++){float fx=min(w-1.001f,max(0.f,(x-1.f)/k)),fy=min(h-1.001f,max(0.f,(y-1.f)/k));int a=fx,b=fy;fx-=a;fy-=b;d.image[y*d.w+x]+=mix(mix(Top[b*w+a],Top[b*w+a+1],fx),mix(Top[(b+1)*w+a],Top[(b+1)*w+a+1],fx),fy);}}}
