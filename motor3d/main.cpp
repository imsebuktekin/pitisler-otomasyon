// ./ciz film <gen> <yuk>  -> stdin'den kare tarifleri okur (film.hpp, engine/yonetmen.js yazar)
// Pitişler 3B çizici: ./ciz <model> <hareket> <arka 0-255> <gen> <yuk> <ilk> <adet> <toplam> -> ham RGB (stdout)
#include "insan.hpp"
#include "sahne.hpp"
#include "film.hpp"
static float BG=0;static string MODEL,HAREKET;static int TOP=12;
V Stage::background(float x,float y){return FILM?gokIsini(*this,x,y):gray(BG);}
void Stage::run(int fi){
 frame=fi;verts.clear();faces.clear();Act a=act(HAREKET,float(fi)/TOP);
 if(MODEL.rfind("sahne:",0)==0){bool dik=h>w;string ad=MODEL.substr(6);bool ic=ad=="home"||ad=="ev_ici"||ad=="mutfak";
  V eye={0,dik?3.0f:2.55f,8.4f},t={0,dik?1.75f:ic?1.95f:1.95f,-4.5f};view(eye,t,dik?8.2f:14.6f,t,0);
  sun({-.45f,.85f,.60f},{0,.5f,-4.f},19.f);keep=9;softness=.5f;aoStrength=.7f;grain=0;vignette=0;exposure=ad=="night"||ad=="gece"?.80f:1.04f;bloom=0;
  if(!sahneCiz(*this,ad,dik)){fprintf(stderr,"bilinmeyen sahne: %s\n",ad.c_str());exit(3);}raster<true>();raster<false>();resolve();print();return;}
 V t={.02f,1.42f,0};view(t+V{0,.85f,9},t,3.7f*w/h,t,0);
 sun({-.55f,.95f,.75f},{0,1.0f,0},5.6f);keep=.96f;softness=.3f;aoStrength=.75f;grain=0;vignette=0;exposure=1.03f;bloom=0;fogAmount=0;
 if(!insanCiz(*this,MODEL,a)&&!hayvanCiz(*this,MODEL,a,fi,TOP)&&!aracCiz(*this,MODEL,a,fi,TOP)){fprintf(stderr,"bilinmeyen model: %s\n",MODEL.c_str());exit(3);}
 raster<true>();raster<false>();resolve();print();}
int main(int c,char**v){if(c==4&&string(v[1])=="film")return filmCek(atoi(v[2]),atoi(v[3]));if(c!=9)return 2;if(getenv("ON"))YONI=atof(getenv("ON"));MODEL=v[1];HAREKET=v[2];BG=atof(v[3]);TOP=atoi(v[8]);Stage d('b',atoi(v[4]),atoi(v[5]));for(int i=0;i<atoi(v[7]);i++)d.run(atoi(v[6])+i);}
