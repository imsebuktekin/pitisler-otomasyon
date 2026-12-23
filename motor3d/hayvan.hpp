#pragma once
#include "pitis.hpp"
// Parametreli hayvanlar. Yerel eksen: +Z ön, +Y yukarı. Yeni hayvan = HAY tablosuna bir satır.
struct Hay{
 V renk,karin,ic,ayak;          // ana renk, karın/yüz rengi, kulak içi, tırnak/pati
 V govde={.52f,.47f,.66f};      // gövde yarıçapları
 float bacak=.60f,bacakR=.125f; // bacak boyu ve kalınlığı
 V kafa={.60f,.55f,.53f};float boyun=0; // boyun: kafa ne kadar yukarı/ileri
 string burun="domuz";          // domuz kedi uzun genis kisa
 V burunRenk,burunUc=rgb(0x3a2426);
 string kulak="sivri";          // sivri dusuk yuvarlak uzun esek kucuk
 string kuyruk="kivrik";        // kivrik uzun tuy puskul top
 string ek="";                  // yele aslan boynuz yun leke cizgi maske hortum
 V ekRenk=rgb(0x6b4326);V iris=rgb(0x7a4320);int tuy=CLOTH;float gozK=1;};
// Oturma ve emniyet kemeri (araba sahnesi): model adına "_o<0-100>" eklenir, sayı kemerin ne kadar çekildiğidir (0 = takılı değil, 100 = klik).
inline bool OTUR=false,TUT=false;/* TUT: iki eliyle nesne tutuyor (aile; model adına "_t") */inline float KEMER=0;
void oturus(Stage&d,Space r,const Hay&H,const Act&a,float by,float sy){
 float gx=H.govde.x,gy=H.govde.z*sy,gz=H.govde.y;V kc=H.karin;
 pat(d,r.child({0,by-.10f,gz*.62f}),{gx*.72f,gy*.72f,gz*.46f},kc,3,.01f,40,.95f,H.tuy);
 for(int i:{-1,1}){float sal=.035f*sinf(a.ph+i);V hip={gx*.62f*i,.24f,.12f},ft={gx*.86f*i,.22f+sal,.66f};
  d.tube(H.tuy,14,20,[&](float u){return r(mix(hip,ft,u)+Y*(.05f*sinf(pi*u)));},H.renk,H.bacakR*1.55f,H.bacakR*1.12f);
  pat(d,r.child(ft+V{0,.07f,.04f},rx(-.25f)),{H.bacakR*1.25f,H.bacakR*1.55f,H.bacakR*.95f},H.ayak,3+i,.008f,24,.9f);
  float el=a.joy?.62f*a.hop+.10f:a.talk&&i>0?.45f*a.jest:0;V om={gx*.80f*i,by+gy*.38f,.10f},pa={gx*(1.22f+.25f*el)*i,by-.16f+el*1.02f,gz*.72f+.06f-.12f*el};
  d.tube(H.tuy,14,20,[&](float u){return r(mix(om,pa,u)+X*(i*.10f*sinf(pi*u)));},H.renk,H.bacakR*1.25f,H.bacakR);pat(d,r.child(pa),gray(H.bacakR*1.18f),H.ayak,5+i,.008f,24,.92f);}
 // kemer: omuzdan kalçaya çapraz kayış + kucak kayışı, gövde yüzeyine oturur; k ile çekilir, sonunda kırmızı düğmeli toka
 V kay=rgb(0x2f6fe8);auto yuzey=[&](float x,float y){float q=sat(1-sq(x/(gx*1.06f))-sq((y-by)/(gy*1.05f)));float g=gz*1.06f*sqrtf(q),k=gz*.62f+gz*.46f*sqrtf(sat(1-sq(x/(gx*.72f))-sq((y-by+.10f)/(gy*.72f))));return max(g,k>gz*.63f?k:0.f)+.030f;};
 float k=KEMER,k1=sat(k/.75f);V A={gx*.66f,by+gy*.62f,0},B={-gx*.50f,by-gy*.40f,0};auto serit=[&](V p,V q,float L,float w){V t=norm(q-p),n=norm(cross(t,Z));d.grid(CLOTH,40,6,[&](float u,float v){V c=mix(p,q,u*L)+n*((v-.5f)*w);return Vertex{r(c.x,c.y,yuzey(c.x,c.y)+.014f*(1-sq(2*v-1))),kay,{u*3,v,0}};},true);};
 serit(A,B,max(.02f,k1),k>.01f?.155f:.001f);float k2=sat((k-.55f)/.45f);serit(B,{gx*.78f,by-gy*.52f,0},max(.02f,k2),k>.55f?.135f:.001f);
 V u=mix(A,B,k1);Space tk=r.child({u.x,u.y,yuzey(u.x,u.y)+.03f});float o=k>.01f?1:.002f;kutu(d,tk,V{.105f,.085f,.035f}*o,rgb(0xdfe4ee),.35f,PANE,20);kutu(d,tk.child({0,-.005f,.035f}),V{.060f,.045f,.018f}*o,k>=.995f?rgb(0x35c46c):rgb(0xee3b45),.4f,PANE,16);}
void bacaklar(Stage&d,Space r,const Hay&H,const Act&a,float sy,float by){
 for(int i:{-1,1})for(int k:{-1,1}){
  float ph=a.ph+(a.run?(k>0?0:pi*.8f)+(i>0?.35f:0):(i*k>0?0:pi)),sw=a.walk?.52f*sinf(ph):a.run?.95f*sinf(ph):a.joy?.45f*a.hop*k:0,lift=(a.walk?.13f:a.run?.22f:0)*max(0.f,cosf(ph));
  float gx=H.govde.x*.50f,gz=H.govde.z*.50f;V hip={gx,by+.02f,-.18f+gz*k},ft={gx+.01f,.10f+lift,hip.z+.46f*sinf(sw)*H.bacak/.6f};hip.x*=i;ft.x*=i;
  if(a.joy){ft.y+=a.hop*(k>0?.34f:.05f);ft.z+=a.hop*(k>0?.16f:-.10f);ft.x*=1+.18f*a.hop;if(a.st>.05f)ft.y-=.10f*a.st*(k<0);}
  if(a.talk&&k>0&&i>0){ft.y+=.40f*a.jest;ft.z+=(.26f+.07f*sinf(a.ph*3))*a.jest;}
  if(a.sleep){ft={hip.x*1.25f,.10f,hip.z+(k>0?.36f:.10f)};hip.y=by;}
  d.tube(H.tuy,14,20,[&](float u){return r(mix(hip,ft,u)+Z*(.05f*sinf(pi*u)*(sw>0?1:-1)*(a.walk||a.run?1:0)));},H.renk,H.bacakR*1.30f,H.bacakR);
  pat(d,r.child(hip),gray(1)*(H.bacakR*1.36f),H.renk,2,0,24,.92f,H.tuy);
  pat(d,r.child(ft-Y*.02f+Z*.02f,rx(a.walk||a.run?.55f*max(0.f,cosf(ph))*(sw<0?1:-.6f):a.joy?(k>0?-.8f:.6f)*a.hop:a.talk&&k>0&&i>0?-.9f*a.jest:0)),{H.bacakR*1.10f,.09f,H.bacakR*1.28f},H.ayak,3+i+k,.008f,22,.85f);}}
void hayvan(Stage&d,const Hay&H,const Act&a,int kare,int n){
 bool kap=gozKapali(a,kare,n);float ph=a.ph,sy=1-.17f*a.sq+.11f*fabsf(a.st),sx=1/sqrtf(sy);
 float by=(H.bacak+.18f)*(1-.24f*a.sq+.05f*fabsf(a.st)); if(a.sleep)by=H.govde.y*.92f;if(OTUR)by=.13f+H.govde.z*.92f;
 Space r={{0,a.bob*(a.sleep?0:1)+(OTUR?.06f:.42f)*a.hop,0},ry(1.02f)*rx(a.joy?-.30f*a.st*a.hop-.12f*a.hop+.07f*a.sq:a.run?.13f*cosf(ph+.5f)*-1.f+.05f:0)};
 float nef=1+(a.sleep?.035f:.012f)*sinf(ph);
 Space G=r.child({a.walk?.025f*sinf(ph):0,by,-.18f},rz(a.walk?.06f*sinf(ph):a.talk?.025f*sinf(ph):0)*ry(a.walk?.05f*cosf(ph):0));
 if(OTUR)G=r.child({0,by,-.02f},rx(-1.52f)*rz(a.talk?.02f*sinf(ph):0));
 pat(d,G,{H.govde.x*nef*sx,H.govde.y*sy*nef,H.govde.z*(a.run?1+.10f*a.st:sx)},H.renk,1,.012f,56,.92f,H.tuy);
 if(H.ek.find("yun")!=string::npos)for(int i=0;i<64;i++){float t=acosf(1-2*(i+.5f)/64),f=i*2.39996f;V q={sinf(t)*cosf(f),cosf(t),sinf(t)*sinf(f)};pat(d,G.child(q*H.govde*.93f),gray(.155f),H.renk,i,.05f,14,1,H.tuy);}
 if(H.ek.find("leke")!=string::npos)for(auto q:{V{.95f,.18f,.30f},V{-.8f,.4f,-.1f},V{.62f,.62f,-.62f},V{.1f,.95f,.15f},V{.86f,-.35f,-.55f}}){V m=norm(q);M B=up(m);d.grid(H.tuy,30,10,[&](float U,float W){float t=U*tau,R=.34f*W*(1+.22f*sinf(3*t+q.z*9)+.12f*sinf(5*t));V k=norm(m+B*V{R*cosf(t),0,R*sinf(t)});V e={spow(k.x,.92f),spow(k.y,.92f),spow(k.z,.92f)};return Vertex{G(e*H.govde*1.022f),H.ekRenk,e};},true);}
 if(H.ek.find("cizgi")!=string::npos)for(int i=0;i<4;i++){float z=(-.45f+.28f*i)*H.govde.z/.66f*1.1f;float R=sqrtf(max(.05f,1-sq(z/H.govde.z)));
   d.tube(H.tuy,22,8,[&](float u){float t=(u-.5f)*1.9f;return G(H.govde.x*R*1.0f*sinf(t),H.govde.y*R*1.0f*cosf(t),z+.03f*cosf(t*3));},H.ekRenk,.032f,.02f);}
 if(OTUR)oturus(d,r,H,a,by,sy);else bacaklar(d,r,H,a,sy,by-.08f);
 // kuyruk (otururken koltuğun arkasında kalır, çizilmez)
 if(!OTUR){
 V kb={0,by+H.govde.y*.35f,-.18f-H.govde.z*.90f};float kg=(H.kuyruk=="tuy"?.7f:1),km=a.joy?3:a.talk?2:a.run?1:a.idle?2:1,ka=(a.joy?.52f:a.sad||a.sleep?.03f:a.run?.20f:a.walk?.30f:.30f)*kg;auto SAL=[&](float u){return ka*sinf(ph*km-u*1.5f);};float sal=SAL(1),kdik=a.joy?.35f*hiz(a.k-.07f):a.run?-.10f:0;kb.y+=0;
 if(H.kuyruk=="kivrik")d.tube(CLOTH,40,10,[&](float u){float q=u*tau*1.6f+(a.joy?ph*2:sal);return r(.10f*cosf(q)*u,kb.y+.10f*sinf(q)*u,kb.z-.24f*u);},H.ic,.042f,.028f);
 else if(H.kuyruk=="uzun"){float dik=a.sad||a.sleep?-.25f:.62f;d.tube(H.tuy,26,14,[&](float u){return r(SAL(u)*u*u*.8f,kb.y+(dik-kdik)*u*u*.9f+(dik>0?.12f*u:0),kb.z-.55f*sinf(u*1.9f));},H.renk,.085f,.06f);
   V t={sal*.8f,kb.y+(dik-kdik)*.9f+(dik>0?.12f:0),kb.z-.55f*sinf(1.9f)};pat(d,r.child(t),gray(.066f),H.ek.find("cizgi")!=string::npos?H.ekRenk:H.renk,3,0,16,1,H.tuy);}
 else if(H.kuyruk=="tuy"){float dik=a.sad||a.sleep?-.25f:.55f;d.loft(H.tuy,30,22,[&](float u){float q=.06f+.20f*powf(sinf(pi*min(1.f,u*.93f+.04f)),.8f);return Vertex{r(SAL(u)*u*.9f,kb.y+(dik-kdik)*u*u*1.25f,kb.z-.62f*u),u>.68f?H.karin:H.renk,{q,q,0}};});}
 else if(H.kuyruk=="puskul"){d.tube(H.tuy,20,10,[&](float u){return r(SAL(u)*u*.7f,kb.y-.62f*u*u-kdik*.6f*u*u+.06f*u,kb.z-.20f*sinf(u*2.2f));},H.renk,.045f,.032f);pat(d,r.child({sal*.7f,kb.y-.60f-kdik*.6f,kb.z-.16f}),{.085f,.15f,.085f},H.ekRenk,2,.03f,20,1,H.tuy);}
 else if(H.kuyruk=="top")pat(d,r.child({0,kb.y+.05f,kb.z-.06f}),gray(.15f),H.karin,2,.05f,24,1,H.tuy);
 }
 // kafa
 float nod=a.walk?.06f*sinf(ph*2-.8f):a.run?.12f*sinf(ph-.4f):a.joy?-.20f*a.hop-.18f*hiz(a.k-.03f)+.16f*a.sq:a.sad?.26f+.05f*sinf(ph):a.sleep?.30f:a.talk?-.03f+.075f*sinf(ph*2-.6f):.04f*sinf(ph-.7f);
 V hc={0,by+.49f*sy+H.boyun,.42f+H.boyun*.55f+(H.govde.z-.66f)*.6f};if(a.sad)hc.y-=.12f+H.boyun*.3f;if(a.sleep)hc={0,H.kafa.y*.86f+.02f*sinf(ph),hc.z+.22f};if(OTUR)hc={0,by+H.govde.z*sy*.82f+H.kafa.y*.62f,.10f};
 Space h=r.child(hc,ry(-.42f-(a.idle?.16f*a.look:a.talk?.09f*sinf(ph):a.sad?-.10f*sinf(ph):0))*rx(nod)*rz(a.talk?.085f*sinf(ph-.5f):a.idle?.075f*a.look:a.walk?-.045f*sinf(ph-.4f):a.sleep?.10f:0));
 if(H.boyun>.05f&&!a.sleep)boru(d,r,{0,by+.10f,.24f+(H.govde.z-.66f)*.6f},hc-Y*.10f-Z*.05f,.30f,H.renk,.25f,H.tuy);
 if(H.ek.find("aslan")!=string::npos)for(int i=0;i<26;i++){float t=tau*i/13,R=i<13?.62f:.50f;pat(d,h.child({R*sinf(t),R*cosf(t)*.98f+.02f,i<13?-.12f:.10f},rz(-t)),{.20f,.25f,.19f},i%2?H.ekRenk:H.ekRenk*1.10f,i,.06f,18,1,FUR_);}
 if(H.ek.find("yun")!=string::npos)for(int i=0;i<14;i++){float t=tau*i/14*1.0f;pat(d,h.child({.30f*sinf(t)*(i%2?1:.5f),.50f+.05f*cosf(t*2),-.02f+.24f*cosf(t)}),gray(.16f),H.renk,i,.05f,14,1,H.tuy);}
 V kr=H.ek.find("yun")!=string::npos?H.karin:H.renk;
 pat(d,h,H.kafa,kr,9,.01f,64,.92f,H.tuy);
 if(H.ek.find("yele")!=string::npos)for(int i=0;i<9;i++){float u=i/8.f;V p=mix(V{0,H.kafa.y*1.02f,.20f},V{0,-.55f,-.62f},u)+V{0,.16f*sinf(pi*u),-.30f*sinf(pi*u)};pat(d,h.child(p,rx(-.6f-u)),{.10f,.17f,.15f},H.ekRenk,i,.05f,18,.95f,FUR_);}
 if(H.ek.find("boynuz")!=string::npos)for(int j:{-1,1})d.tube(CLOTH,16,14,[&](float u){return h(j*(.24f+.17f*sinf(u*1.6f)),H.kafa.y*.80f+.26f*u,-.02f-.03f*u);},rgb(0xfff0d2),.070f,.022f);
 // kulaklar
 for(int j:{-1,1}){
  float fl=(a.walk?.15f*sinf(ph*2-1.2f):a.run?.30f*sinf(ph-1.1f)+.15f:a.joy?.75f*hiz(a.k-.06f)+.20f*a.sq:a.sad||a.sleep?0:a.talk?.10f*sinf(ph*2-.9f):.05f*sinf(ph)+(j>0?.32f*(darbe(a.k,.44f,.05f)+darbe(a.k,.53f,.05f)):0));bool uz=H.kulak=="uzun",es=H.kulak=="esek";
  if(H.kulak=="sivri"||H.kulak=="kucuk"||uz||es){
   float L=uz?.92f:es?.70f:H.kulak=="kucuk"?.36f:.44f,W=uz?.17f:es?.155f:.245f;float yat=(uz?.16f:es?.30f:.55f)+fl*(uz||es?.8f:1)+(a.sad||a.sleep?(uz||es?1.0f:.45f):0);
   Space ear=h.child({(uz||es?.27f:.40f)*j*H.kafa.x/.6f,H.kafa.y*.80f,-.02f},rz(-j*yat)*rx(uz||es?-.10f:.35f));
   auto en=[&](float v){return uz||es?W*(.55f+.9f*v)*powf(max(0.f,1-powf(v,3.2f)),.6f):W*powf(1-v,.6f)*(1+.3f*v);};
   d.grid(H.tuy,30,18,[&](float u,float v){float w=en(v);V q={w*sinf(u*tau),L*v,w*.42f*cosf(u*tau)+.10f*v*v};return Vertex{ear(q),v>.80f&&es?H.ekRenk:kr,q};},true);
   d.grid(CLOTH,24,14,[&](float u,float v){float w=en(v)*.66f;V q={w*sinf(u*tau),.05f+L*.80f*v,.05f+w*.42f*cosf(u*tau)+.085f*v*v};return Vertex{ear(q),H.ic,q};},true);}
  else if(H.kulak=="yuvarlak"){float R=H.ek.find("hortum")!=string::npos?.42f:.20f;Space ear=h.child({(H.kafa.x*.72f+R*.45f)*j,H.kafa.y*(R>.3f?.25f:.70f),-.06f},ry(-j*(.35f+(R>.3f?fl:0))));pat(d,ear,{R,R*1.08f,R*.42f},kr,4,.01f,32,1,H.tuy);pat(d,ear.child({0,-.01f,R*.26f}),{R*.68f,R*.74f,R*.25f},H.ic,4,.01f,28,1);}
  else if(H.kulak=="dusuk"){Space ear=h.child({H.kafa.x*.80f*j,H.kafa.y*.52f,.0f},rz(j*(.30f+fl*.9f))*ry(j*.25f));pat(d,ear.child({.05f*j,-.27f,0}),{.165f,.35f,.10f},H.ekRenk,4,.02f,32,.95f,H.tuy);}
 }
 // yüz: göz çevresi / maske
 if(H.ek.find("maske")!=string::npos)for(int j:{-1,1})pat(d,h.child({.25f*j,-.10f,H.kafa.z*.55f},ry(.45f*j)),{.27f,.29f,.21f},H.karin,5,.01f,30,.95f,H.tuy);
 float gx=.235f*H.kafa.x/.6f,gz=H.kafa.z*.853f,gy=.115f*H.kafa.y/.55f;bool krb=H.ek=="kurbaga";if(krb){gx=.27f;gz=.20f;gy=H.kafa.y*.98f;for(int j:{-1,1})pat(d,h.child({gx*j,gy-.02f,.02f}),gray(.20f),H.renk,2,.01f,28,1);}
 for(int j:{-1,1}){goz(d,h.child({gx*j,gy,gz},ry(j*.40f)*rx(-.1f)),H.gozK,j,a,H.iris,kap);
  if(!krb)kas(d,h.child({gx*j,.115f+.215f*H.gozK,gz-.02f},ry(j*.4f)),j,a,mix(H.renk,dark,.45f));
  pat(d,h.child({H.kafa.x*.62f*j,-.12f,H.kafa.z*.71f},ry(.75f*j)),{.105f,.075f,.03f},blush,5,.01f,20);}
 float ac=agizAcik(a),eg=a.korku?-.045f:a.sad?-.06f:.075f;
 if(H.burun=="domuz"){Space sn=h.child({0,-.075f,.53f});pat(d,sn,{.205f,.150f,.135f},H.burunRenk,7,.008f,36,.8f);for(int j:{-1,1})pat(d,sn.child({.072f*j,.005f,.122f}),{.030f,.048f,.02f},mouthc,1,0,16);
  agiz(d,h,H.kafa,.215f,-.262f-(a.sad?.03f:0),ac,eg);}
 else if(H.burun=="genis"){V R={.30f,.215f,.27f};Space sn=h.child({0,-.24f,H.kafa.z*.83f});pat(d,sn,R,H.burunRenk,7,.008f,40,.88f);for(int j:{-1,1})pat(d,sn.child({.125f*j,.085f,.215f},ry(.4f*j)),{.034f,.042f,.02f},mix(H.burunRenk,dark,.7f),1,0,16);
  agiz(d,sn,R,.17f,-.055f,ac*.8f,eg*.7f);}
 else if(H.burun=="uzun"){V R={.215f,.165f,.30f};Space sn=h.child({0,-.15f,H.kafa.z*.90f});pat(d,sn,R,H.burunRenk,7,.008f,40,.95f,H.tuy);pat(d,sn.child({0,.105f,.245f}),{.088f,.068f,.066f},H.burunUc,1,0,24,.95f,PANE);
  agiz(d,sn,R,.145f,-.045f,ac*.85f,eg*.6f);}
 else if(krb){agiz(d,h,H.kafa,.34f,-.10f-(a.sad?.05f:0),ac*1.1f,a.sad?-.05f:.10f);for(int j:{-1,1})pat(d,h.child({.05f*j,.06f,H.kafa.z*1.0f}),gray(.014f),H.burunUc,1,0,10);}
 else {V R={.10f,.095f,.10f};for(int j:{-1,1})pat(d,h.child({.082f*j,-.155f,H.kafa.z*.93f}),{.125f,.10f,.10f},H.burunRenk,7,.008f,28,1,H.tuy);
  pat(d,h.child({0,-.085f,H.kafa.z*1.06f}),{.058f,.043f,.04f},H.burunUc,1,0,20,.95f,PANE);
  if(ac>.015f)pat(d,h.child({0,-.245f-ac*.25f,H.kafa.z*.92f}),{.075f,.03f+ac*.55f,.06f},mouthc,1,0,24,1);
  for(int j:{-1,1})d.tube(CLOTH,12,8,[&](float u){return h(j*(.005f+.115f*u),-.215f-(a.sad?-.03f:.045f)*sinf(pi*u*.9f)+(a.sad?-.05f*u:.02f*u),H.kafa.z*1.055f-.07f*u*u);},dark,.012f);
  if(H.burun=="kedi")for(int j:{-1,1})for(int i=-1;i<=1;i++)d.tube(CLOTH,8,6,[&](float u){return h(j*(.17f+.34f*u),-.15f+.05f*i+.06f*i*u,H.kafa.z*(.93f-.32f*u));},mix(H.renk,wht,.75f),.008f,.004f);
  if(H.burun=="dis")for(int j:{-1,1})kutu(d,h.child({.030f*j,-.265f,H.kafa.z*1.0f}),{.028f,.048f,.016f},wht,.35f,PANE,16);}
 if(H.ek.find("hortum")!=string::npos){float kal=a.joy?1:a.talk?.35f+.25f*sinf(ph):a.walk?.2f*sinf(ph)+.15f:.1f;V p0={0,-.08f,.44f};
  d.tube(CLOTH,34,20,[&](float u){float t=u*(1.2f+1.3f*kal);return h(p0+V{0,-.62f*u+(.95f*kal)*u*u,.10f+.42f*sinf(min(2.4f,t))});},H.renk,.155f,.085f);}
}
// Kuşlar
struct Kus{V renk,karin,kanat,gaga;V govde={.44f,.46f,.54f};float boyun=.42f,kafa=.33f;string gagaT="kisa",kuyruk="kisa",ek="";V ekRenk=rgb(0xe3263a);V iris=rgb(0x5a3018);float bacak=.34f;};
void kus(Stage&d,const Kus&K,const Act&a,int kare,int n){
 bool kap=gozKapali(a,kare,n);float ph=a.ph,sy=1-.17f*a.sq+.11f*fabsf(a.st),L=a.sleep?.06f:K.bacak,by=L*(1-.35f*a.sq)+K.govde.y*.92f*sy;
 Space r={{0,a.bob+.42f*a.hop,0},ry(1.0f)*rx(a.joy?-.25f*a.st*a.hop-.08f*a.hop:0)};
 for(int j:{-1,1})if(!a.sleep){float p=ph+(j>0?0:pi),sw=a.walk?.30f*sinf(p):a.run?.42f*sinf(p):0,li=(a.walk||a.run?.12f:0)*max(0.f,cosf(p));V hip={.16f*j,L+.12f,0},ft={.17f*j,.05f+li,.02f+sw};boru(d,r,hip,ft,.040f,K.gaga);
  if(K.gagaT=="yassi")pat(d,r.child(ft+Z*.10f),{.13f,.035f,.17f},K.gaga,1,0,20,.8f);else for(int i=-1;i<=1;i++)boru(d,r,ft,ft+V{.085f*i,-.02f,.16f},.030f,K.gaga,.018f);}
 Space G=r.child({0,by,-.05f},rx(-.12f)*rz(a.walk?.07f*sinf(ph):0));pat(d,G,K.govde*V{1,sy*(1+(a.sleep?.03f:.012f)*sinf(ph)),1},K.renk,1,.012f,50,.96f,FUR_);
 pat(d,G.child({0,-.05f,.12f}),K.govde*V{.80f,.80f,.86f},K.karin,1,.012f,44,.98f,FUR_);
 // kuyruk
 int nt=K.kuyruk=="horoz"?9:5;for(int i=0;i<nt;i++){float u=nt>1?i/(nt-1.f)-.5f:0;if(K.kuyruk=="horoz"){float R=.62f+.20f*(1-fabsf(u)*1.4f);V c=i%3==0?rgb(0x1f6f68):i%3==1?rgb(0x243f86):rgb(0x2f9a6a);
    d.loft(FUR_,22,12,[&](float t){float g=2.3f*t,w=.03f+.075f*sinf(pi*min(1.f,.12f+t*.86f));return Vertex{r(V{.30f*u*(1+t),by+.16f+R*sinf(g)*.95f,-.40f-R*(1-cosf(g))*.62f}+X*(.03f*sinf(ph)*t)),c,{w,w*.45f,0}};},X);}
   else pat(d,r.child({.20f*u,by+.20f,-.58f},rx(.55f)*ry(u*1.1f)),{.085f,.04f,.24f},K.kanat,i,.01f,18,1,FUR_);}
 // kanatlar
 for(int j:{-1,1}){float f=a.joy?.15f+(a.hop>0?1.05f+.55f*sinf(ph*5):.25f*a.sq):a.run?.55f+.45f*sinf(ph*2):a.talk?.12f+.95f*a.jest*(j<0)*(.75f+.25f*sinf(ph*4))+.08f*sinf(ph*2):a.walk?.10f+.07f*sinf(ph*2):.05f+.03f*sinf(ph)+.22f*darbe(a.k,.55f,.08f);Space w=G.child({K.govde.x*.90f*j,.12f,-.02f},rz(j*f));
  pat(d,w.child({.03f*j,-.17f,-.06f},rx(.25f)),{.075f,.25f,.32f},K.kanat,2,.01f,32,.95f,FUR_);for(int i=0;i<3;i++)pat(d,w.child({.055f*j,-.24f-.05f*i,-.22f-.05f*i},rx(.5f)),{.05f,.085f,.17f},K.kanat*(.90f-.05f*i),i,.01f,16,1,FUR_);}
 // boyun + kafa
 V hc={0,by+K.boyun,.24f};if(a.sad)hc=hc+V{0,-.12f,.06f};if(a.sleep)hc=hc+V{0,-.16f,.02f};if(a.walk)hc.z+=.085f*sinf(ph*2)+.03f*sinf(ph*4);hc.y+=.06f*a.st-.05f*a.sq;
 boru(d,r,{0,by+.08f,.10f},hc-Y*.05f,K.kafa*.95f,K.renk,K.kafa*.74f,FUR_);
 Space h=r.child(hc,ry(-.40f-(a.idle?.30f*a.look:a.talk?.10f*sinf(ph):0))*rx(a.sad?.25f+.04f*sinf(ph):a.sleep?.35f:a.joy?-.25f*a.hop+.12f*a.sq:.05f*sinf(ph*(a.talk?2:1)))*rz(a.talk?.09f*sinf(ph-.5f):a.idle?.16f*a.look:0));V kr=gray(K.kafa)*V{1,.98f,.95f};bool bay=K.ek=="baykus";
 pat(d,h,kr,K.renk,4,.01f,50,.97f,FUR_);
 if(bay)for(int j:{-1,1}){pat(d,h.child({.165f*j,.02f,K.kafa*.66f},ry(.32f*j)),{.215f,.225f,.12f},K.karin,2,.02f,34,1,FUR_);d.tube(FUR_,12,12,[&](float u){return h(j*(.24f+.10f*u),K.kafa*.70f+.24f*u,0);},K.kanat,.10f,.012f);}
 for(int j:{-1,1}){float gk=bay?1.05f:K.kafa/.33f*.70f;goz(d,h.child({(bay?.165f:K.kafa*.52f)*j,.055f,K.kafa*(bay?.93f:.80f)},ry(j*(bay?.28f:.55f))),gk,j,a,K.iris,kap);
  if(!bay)pat(d,h.child({K.kafa*.70f*j,-.085f,K.kafa*.66f},ry(.8f*j)),{.06f,.045f,.02f},blush,5,.01f,16);}
 // gaga
 float ac=a.korku?.62f:a.talk?.08f+.46f*fabsf(sinf(ph*2.5f)):a.joy?.42f:.06f;if(a.sad||a.sleep)ac=0;float gl=K.gagaT=="uzun"?.36f:K.gagaT=="yassi"?.30f:.21f,gw=K.gagaT=="yassi"?.145f:bay?.07f:.092f;
 for(int j:{1,-1}){Space g=h.child({0,-.075f,K.kafa*.80f},rx(-j*ac*.55f+(bay?.55f:0)));d.loft(CLOTH,18,18,[&](float u){float w=K.gagaT=="yassi"?gw*(.75f+.35f*sinf(pi*u*.9f))*powf(1-u*u*u*u,.5f):gw*powf(1-u,.75f);w=max(w,.003f);return Vertex{g(0,j*.022f-(K.gagaT=="yassi"?0:.07f*u*u)*(j>0),gl*u*(j>0?1:.86f)),K.gaga*(j>0?1:.88f),{w*(K.gagaT=="yassi"?1.f:.72f),w*(K.gagaT=="yassi"?.34f:1.f),0}};},Y);}
 if(ac>.2f)pat(d,h.child({0,-.085f,K.kafa*.90f}),{gw*.6f,.03f,.08f},mouthc,1,0,16);
 if(K.ek=="ibik"){for(int i=0;i<4;i++){float t=.55f-.42f*i;pat(d,h.child({0,K.kafa*1.0f*cosf(t*.9f)+.045f,K.kafa*.9f*sinf(t)},rx(t*.8f)),{.042f,.115f-.012f*abs(i-1),.075f},K.ekRenk,i,.01f,20,.95f);}for(int j:{-1,1})pat(d,h.child({.045f*j,-.235f,K.kafa*.86f}),{.043f,.095f,.035f},K.ekRenk,2,.01f,18);}
 if(K.ek=="tutam")for(int i=-1;i<=1;i++)d.tube(FUR_,10,8,[&](float u){return h(.07f*i*u,K.kafa*.95f+.15f*u,-.05f*u);},K.renk,.035f,.01f);
}
Hay H(V r,V k,V ic,V ay){Hay h;h.renk=r;h.karin=k;h.ic=ic;h.ayak=ay;h.burunRenk=k;return h;}

// Arı, balık, karınca: kendine özgü gövdeler (aynı yüz, göz ve hareket sistemi)
void yuzKisa(Stage&d,Space h,V R,const Act&a,int kare,int n,float gk,V iris){bool kap=gozKapali(a,kare,n);for(int j:{-1,1}){goz(d,h.child({R.x*.42f*j,R.y*.20f,R.z*.86f},ry(j*.42f)*rx(-.1f)),gk,j,a,iris,kap);pat(d,h.child({R.x*.66f*j,-R.y*.22f,R.z*.70f},ry(.75f*j)),{.085f,.06f,.03f},blush,5,.01f,20);}
 agiz(d,h,R,R.x*.36f,-R.y*.34f-(a.sad?.03f:0),agizAcik(a),a.sad?-.05f:.07f);}
void anten(Stage&d,Space h,V R,const Act&a,V c){for(int j:{-1,1}){float l=.10f*sinf(a.ph*2-1.f)+.30f*a.st;V u={j*(.20f+.05f*l),R.y+.40f-(a.sad||a.sleep?.22f:0),.12f+l*.5f};d.tube(CLOTH,16,8,[&](float t){return h(mix(V{.12f*j,R.y*.85f,.05f},u,t)+V{0,.08f*sinf(pi*t),0});},c,.030f,.022f);pat(d,h.child(u),gray(.065f),c,1,0,16);}}
void ari(Stage&d,const Act&a,int kare,int n){V sar=rgb(0xffc933),sy=rgb(0x4a3040);float yuk=a.sleep?.42f:1.05f+.09f*sinf(a.ph)+.35f*a.hop-.10f*a.sq,sq=1-.12f*a.sq+.10f*fabsf(a.st);
 Space r={{0,yuk,0},ry(1.0f)*rx((a.walk||a.run?.16f:0)-.25f*a.st*a.hop+.05f*sinf(a.ph))*rz(.05f*sinf(a.ph))};V G={.44f,.42f*sq,.60f};
 d.globe(FUR_,64,44,[&](V q,float,float){float z=q.z;V c=(z>-.62f&&z<-.36f)||(z>-.12f&&z<.14f)?sy:sar;return Vertex{r(q*G+V{0,0,-.30f}),c,q*G};});
 d.loft(CLOTH,10,12,[&](float u){return Vertex{r(0,0,-.86f-.20f*u),sy,gray(max(.004f,.07f*(1-u)))};});
 float w=a.sleep?.1f:sinf(a.ph*(a.talk||a.idle||a.walk?6:7));for(int j:{-1,1})for(int k:{0,1}){Space k2=r.child({.16f*j,.36f*sq,-.22f-.22f*k},rz(-j*(.62f+.42f*w-.18f*k))*rx(-.25f));pat(d,k2.child({0,.36f-.08f*k,0},ry(j*.3f)),{.21f-.04f*k,.38f-.09f*k,.035f},rgb(0xd9f2ff),k,0,28,1,PANE);}
 for(int j:{-1,1})for(int k:{0,1})boru(d,r,{.22f*j,-.28f,-.12f-.26f*k},{.25f*j,-.50f-.05f*sinf(a.ph-k),-.06f-.28f*k},.035f,sy,.045f);
 Space h=r.child({0,.16f,.42f},ry(-.42f-.14f*a.look)*rx(.05f*sinf(a.ph*2-.6f)+(a.sad||a.sleep?.22f:0))*rz(.07f*sinf(a.ph-.5f)*(a.talk||a.idle)));V R={.43f,.41f,.40f};pat(d,h,R,sar,3,.01f,52,.96f,FUR_);anten(d,h,R,a,sy);yuzKisa(d,h,R,a,kare,n,.98f,rgb(0x5a3018));}
void balik(Stage&d,const Act&a,int kare,int n){V tu=rgb(0xff8a3c),be=rgb(0xfff6ec),yz=rgb(0xffb04a);float hz=a.run?1.f:a.walk?.7f:.35f;float yuk=.92f+.07f*sinf(a.ph)+.45f*a.hop-.06f*a.sq;Space r={{0,yuk,0},ry(1.18f)*rx(-.35f*a.st*a.hop)*rz(.04f*sinf(a.ph))};
 auto kv=[&](float z){return .30f*hz*sinf(a.ph*(a.run||a.walk||a.joy?2:1)+z*2.4f)*sq(sat((.45f-z)*.8f));}; // gövde dalgası kuyruğa doğru büyür
 V G={.42f,.52f*(1-.10f*a.sq+.08f*fabsf(a.st)),.74f};
 d.globe(CLOTH,72,52,[&](V q,float,float){float z=q.z;bool b=(z>.20f&&z<.44f)||(z>-.50f&&z<-.26f);V p=q*G;return Vertex{r(p+X*kv(p.z)),b?be:tu,p};});
 for(int j:{-1,1})d.grid(CLOTH,18,18,[&](float u,float v){float w=(.10f+.34f*u)*(2*v-1);V p={0,w*1.25f+.10f*j*u,-.64f-.52f*u*(1-.25f*fabsf(2*v-1))};return Vertex{r(p+X*(kv(p.z)*1.35f+.012f*j)),yz,{u,v,0}};});
 d.grid(CLOTH,22,12,[&](float u,float v){float z=.28f-.72f*u;V p={0,.44f*sqrtf(max(.05f,1-sq(z/.80f)))+.30f*v*sinf(pi*min(1.f,u*.9f+.10f)),z-.12f*v};return Vertex{r(p+X*(kv(p.z)+.02f*sinf(a.ph*2-u*3)*v)),yz,{u,v,0}};});
 for(int j:{-1,1}){Space f=r.child({.37f*j,-.10f,.06f},ry(-j*(.75f+.38f*sinf(a.ph*2)+.5f*a.jest))*rz(-j*.35f));pat(d,f.child({0,-.05f,-.20f}),{.035f,.15f,.25f},yz,1,0,24,1);}
 for(int j:{-1,1})goz(d,r.child({.30f*j,.12f,.50f},ry(j*.95f)),1.12f,j,a,rgb(0x3a6ea8),gozKapali(a,kare,n));for(int j:{-1,1})pat(d,r.child({.36f*j,-.12f,.42f},ry(1.0f*j)),{.075f,.055f,.03f},blush,5,.01f,18);
 agiz(d,r.child({0,0,0},ry(-.10f)),G,.13f,-.13f,agizAcik(a)*.8f,a.sad?-.04f:.045f);}
void karinca(Stage&d,const Act&a,int kare,int n){V c=rgb(0xb5482e),k=rgb(0x7a2c1e);float sy=1-.16f*a.sq+.10f*fabsf(a.st),by=(a.sleep?.30f:.58f)*(1-.2f*a.sq);Space r={{0,.40f*a.hop+a.bob,0},ry(1.02f)*rx(-.28f*a.st*a.hop)};
 pat(d,r.child({0,by+.10f,-.66f},rx(.25f+.05f*sinf(a.ph*2-1))),{.36f,.34f*sy,.46f},c,2,.01f,44,.96f);pat(d,r.child({0,by,-.12f}),{.23f,.22f*sy,.28f},c,2,.01f,34);
 for(int j:{-1,1})for(int i=0;i<3;i++){float p=a.ph+((i+(j>0))&1?pi:0),sw=a.walk?.18f*sinf(p):a.run?.26f*sinf(p):0,li=(a.walk||a.run?.14f:0)*max(0.f,cosf(p))+a.hop*(i==0?.30f:.04f)+(a.talk&&i==0&&j>0?.45f*a.jest:0);V h={.15f*j,by-.05f,.02f-.16f*i},m={.42f*j,by+.10f+li*.6f,.12f-.22f*i+sw*.5f},f={.50f*j,.05f+li,.16f-.26f*i+sw+(a.talk&&i==0&&j>0?.18f*a.jest:0)};boru(d,r,h,m,.045f,k);boru(d,r,m,f,.045f,k,.038f);pat(d,r.child(m),gray(.052f),k,1,0,14);pat(d,r.child(f),{.06f,.045f,.075f},k,1,0,16);}
 Space h=r.child({0,by+.40f-(a.sad||a.sleep?.14f:0),.32f},ry(-.42f-.16f*a.look)*rx((a.sad||a.sleep?.24f:0)+.06f*sinf(a.ph*2-.6f)-.2f*a.hop)*rz(a.talk?.08f*sinf(a.ph-.5f):.06f*a.look));V R={.48f,.45f,.44f};pat(d,h,R,c,3,.01f,54,.95f);anten(d,h,R,a,k);yuzKisa(d,h,R,a,kare,n,1.08f,rgb(0x4a2a1a));}
bool hayvanCiz(Stage&d,const string&ad,const Act&a,int kare,int n){
 auto C=[](unsigned x){return rgb(x);};
 if(ad=="domuz"){Hay h=H(C(0xff9fb0),C(0xffc0ca),C(0xf58ba0),C(0x7a4a3c));h.burunRenk=C(0xf58ba0);hayvan(d,h,a,kare,n);}
 else if(ad=="kedi"){Hay h=H(C(0xf59a3c),C(0xfff1dc),C(0xffa6ae),C(0xfff1dc));h.govde={.42f,.40f,.60f};h.bacakR=.10f;h.burun="kedi";h.burunUc=C(0xf2768f);h.kuyruk="uzun";h.ek="cizgi maske";h.ekRenk=C(0xd06a1c);h.iris=C(0x3f9a3a);h.tuy=FUR_;h.gozK=1.08f;hayvan(d,h,a,kare,n);}
 else if(ad=="kopek"){Hay h=H(C(0xd79a5b),C(0xfff0d8),C(0xf2b0a0),C(0xfff0d8));h.govde={.45f,.43f,.62f};h.bacakR=.115f;h.burun="uzun";h.kulak="dusuk";h.kuyruk="uzun";h.ek="maske";h.ekRenk=C(0x7c4a28);h.tuy=FUR_;hayvan(d,h,a,kare,n);}
 else if(ad=="esek"){Hay h=H(C(0x9a9cab),C(0xf0ece6),C(0xf0b8b8),C(0x54505c));h.govde={.48f,.47f,.70f};h.bacak=.74f;h.bacakR=.11f;h.kafa={.50f,.54f,.52f};h.boyun=.20f;h.burun="genis";h.kulak="esek";h.kuyruk="puskul";h.ek="yele";h.ekRenk=C(0x4c4754);h.tuy=FUR_;hayvan(d,h,a,kare,n);}
 else if(ad=="at"){Hay h=H(C(0xb5713d),C(0xf5e2c8),C(0xe8a890),C(0x4a3024));h.govde={.48f,.48f,.74f};h.bacak=.84f;h.bacakR=.11f;h.kafa={.47f,.55f,.52f};h.boyun=.32f;h.burun="genis";h.kulak="kucuk";h.kuyruk="puskul";h.ek="yele";h.ekRenk=C(0x5a3420);h.tuy=FUR_;hayvan(d,h,a,kare,n);}
 else if(ad=="inek"){Hay h=H(C(0xfbf6ee),C(0xffc4bd),C(0xf5a8a4),C(0x4c3a36));h.govde={.56f,.52f,.76f};h.bacak=.62f;h.burun="genis";h.kulak="dusuk";h.kuyruk="puskul";h.ek="leke boynuz";h.ekRenk=C(0x3f3238);h.tuy=FUR_;hayvan(d,h,a,kare,n);}
 else if(ad=="keci"){Hay h=H(C(0xf4efe6),C(0xffffff),C(0xf2b6ae),C(0x5a4a44));h.govde={.44f,.43f,.62f};h.bacak=.64f;h.bacakR=.10f;h.kafa={.48f,.52f,.50f};h.boyun=.12f;h.burun="genis";h.kulak="dusuk";h.kuyruk="top";h.ek="boynuz";h.ekRenk=C(0xc9b8a2);h.tuy=FUR_;hayvan(d,h,a,kare,n);}
 else if(ad=="kuzu"){Hay h=H(C(0xfffaf0),C(0xf6d3b8),C(0xf2a9a0),C(0x6a544a));h.govde={.50f,.46f,.60f};h.bacak=.50f;h.bacakR=.10f;h.kafa={.47f,.48f,.46f};h.burun="kisa";h.kulak="dusuk";h.kuyruk="top";h.ek="yun";h.ekRenk=C(0xf0c6a8);hayvan(d,h,a,kare,n);}
 else if(ad=="aslan"){Hay h=H(C(0xf6b545),C(0xffe6b0),C(0xf09a70),C(0xffe6b0));h.burun="kedi";h.burunUc=C(0x6b3326);h.kulak="yuvarlak";h.kuyruk="puskul";h.ek="aslan";h.ekRenk=C(0xb4591c);h.kafa={.52f,.50f,.50f};h.tuy=FUR_;hayvan(d,h,a,kare,n);}
 else if(ad=="ayi"){Hay h=H(C(0x9a6238),C(0xe9c79c),C(0xd99a78),C(0x6d4226));h.govde={.60f,.56f,.66f};h.bacak=.50f;h.bacakR=.16f;h.burun="uzun";h.kulak="yuvarlak";h.kuyruk="top";h.tuy=FUR_;hayvan(d,h,a,kare,n);}
 else if(ad=="tilki"){Hay h=H(C(0xf07a2a),C(0xfff4e4),C(0x5a3428),C(0x5a3428));h.govde={.40f,.38f,.60f};h.bacakR=.095f;h.burun="uzun";h.kuyruk="tuy";h.ek="maske";h.tuy=FUR_;h.iris=C(0x8a5a18);hayvan(d,h,a,kare,n);}
 else if(ad=="kurt"){Hay h=H(C(0x8290a6),C(0xeef1f5),C(0xc9a0a8),C(0x5c677a));h.govde={.45f,.44f,.66f};h.bacak=.68f;h.burun="uzun";h.kuyruk="tuy";h.ek="maske";h.tuy=FUR_;h.iris=C(0xb07a1e);hayvan(d,h,a,kare,n);}
 else if(ad=="tavsan"){Hay h=H(C(0xf5efe8),C(0xffffff),C(0xffb0ba),C(0xffffff));h.govde={.42f,.44f,.52f};h.bacak=.40f;h.bacakR=.11f;h.kafa={.52f,.50f,.48f};h.burun="dis";h.burunUc=C(0xf2768f);h.kulak="uzun";h.kuyruk="top";h.iris=C(0x8a4a30);h.tuy=FUR_;hayvan(d,h,a,kare,n);}
 else if(ad=="fare"){Hay h=H(C(0xa7a9b8),C(0xf4eef0),C(0xffb3bd),C(0xf5b6b6));h.govde={.38f,.38f,.48f};h.bacak=.32f;h.bacakR=.085f;h.kafa={.50f,.47f,.48f};h.burun="dis";h.burunUc=C(0xf2768f);h.kulak="yuvarlak";h.kuyruk="uzun";h.ek="";h.tuy=FUR_;hayvan(d,h,a,kare,n);}
 else if(ad=="sincap"){Hay h=H(C(0xc56a30),C(0xffe9cf),C(0xf0a07c),C(0x8a4520));h.govde={.38f,.42f,.46f};h.bacak=.34f;h.bacakR=.09f;h.kafa={.50f,.47f,.47f};h.burun="dis";h.kulak="kucuk";h.kuyruk="tuy";h.ek="maske";h.tuy=FUR_;hayvan(d,h,a,kare,n);}
 else if(ad=="fil"){Hay h=H(C(0x8fa6bd),C(0xc6d3df),C(0xf0b0b6),C(0xe8e2d6));h.govde={.64f,.60f,.74f};h.bacak=.58f;h.bacakR=.18f;h.burun="yok";h.burunRenk=h.renk;h.burunUc=h.renk;h.kulak="yuvarlak";h.kuyruk="puskul";h.ek="hortum";h.ekRenk=C(0x5a6a7c);hayvan(d,h,a,kare,n);}
 else if(ad=="horoz"){Kus k;k.renk=C(0xe8923a);k.karin=C(0xb5442a);k.kanat=C(0x9a3420);k.gaga=C(0xffc132);k.kuyruk="horoz";k.ek="ibik";k.boyun=.60f;kus(d,k,a,kare,n);}
 else if(ad=="tavuk"){Kus k;k.renk=C(0xfff6ea);k.karin=C(0xfffaf2);k.kanat=C(0xf3dfc6);k.gaga=C(0xffb32e);k.ek="ibik";k.boyun=.52f;kus(d,k,a,kare,n);}
 else if(ad=="civciv"){Kus k;k.renk=C(0xffd83c);k.karin=C(0xffe778);k.kanat=C(0xf7bd22);k.gaga=C(0xff922e);k.govde={.36f,.36f,.38f};k.kafa=.36f;k.boyun=.42f;k.bacak=.20f;k.ek="tutam";kus(d,k,a,kare,n);}
 else if(ad=="ordek"){Kus k;k.renk=C(0xffffff);k.karin=C(0xfffdf6);k.kanat=C(0xe6ecf4);k.gaga=C(0xff9e2c);k.gagaT="yassi";k.boyun=.60f;k.bacak=.22f;k.govde={.42f,.40f,.60f};kus(d,k,a,kare,n);}
 else if(ad=="karga"){Kus k;k.renk=C(0x3a3d52);k.karin=C(0x4b4f6a);k.kanat=C(0x2b2e42);k.gaga=C(0xf2a83a);k.gagaT="uzun";k.boyun=.50f;kus(d,k,a,kare,n);}
 else if(ad=="baykus"){Kus k;k.renk=C(0x9a6a42);k.karin=C(0xf3dcb8);k.kanat=C(0x74492c);k.gaga=C(0xf5a93a);k.ek="baykus";k.kafa=.42f;k.boyun=.58f;k.bacak=.16f;k.iris=C(0xe08a1a);k.govde={.44f,.50f,.42f};kus(d,k,a,kare,n);}
 else if(ad=="kaplumbaga"){Hay h=H(C(0x7cc25a),C(0xf4e6a8),C(0x7cc25a),C(0x5a9a40));h.govde={.50f,.26f,.60f};h.bacak=.20f;h.bacakR=.13f;h.kafa={.40f,.39f,.38f};h.burun="yok2";h.burunRenk=h.renk;h.burunUc=C(0x4a7a34);h.kulak="yok";h.kuyruk="top";h.karin=C(0x7cc25a);h.boyun=.16f;h.gozK=.86f;hayvan(d,h,a,kare,n);
  Space r={{0,a.bob+.42f*a.hop,0},ry(1.02f)*rx(a.joy?-.16f*a.hop:0)};float y=(a.sleep?.28f:.40f);
  d.globe(CLOTH,48,30,[&](V q,float,float){V p=q*V{.60f,.52f,.70f};if(p.y<0)p.y*=.12f;return Vertex{r(p+V{0,y,-.18f}),C(0xa8713a),p};});
  d.ring(CLOTH,r({0,y+.01f,-.18f}),r.B*rx(pi/2),.63f,.055f,C(0xe5c078));
  for(int i=0;i<13;i++){float t=i==0?0:i<7?.62f:1.08f,f=i<7?tau*i/6:tau*(i+.5f)/6;V q={sinf(t)*cosf(f),cosf(t),sinf(t)*sinf(f)};V u=q*V{.60f,.52f,.70f};pat(d,r.child(u+V{0,y,-.18f},up(norm(bol(q,V{.60f,.52f,.70f})))),{.135f,.03f,.135f},C(0xd09a55),i,.02f,18,.8f);}}
 else if(ad=="kurbaga"){Hay h=H(C(0x6cc04a),C(0xf2f2a8),C(0x6cc04a),C(0x4a9a34));h.govde={.48f,.38f,.46f};h.bacak=.16f;h.bacakR=.12f;h.kafa={.58f,.40f,.46f};h.burun="yok";h.burunRenk=h.renk;h.burunUc=h.renk;h.kulak="yok";h.kuyruk="yok";h.gozK=1.05f;h.ek="kurbaga";h.burunUc=C(0x3f7a2c);hayvan(d,h,a,kare,n);}
 else if(ad=="ari")ari(d,a,kare,n);
 else if(ad=="balik")balik(d,a,kare,n);
 else if(ad=="karinca")karinca(d,a,kare,n);
 else return false;
 return true;}
