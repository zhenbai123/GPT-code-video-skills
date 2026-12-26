// 1080p cel photography. Input and emission are packed sRGB 8-bit.
#include <cmath>
#include <cstdint>
#include <algorithm>
#include <vector>
using namespace std;
namespace {
constexpr int W=1920,H=1080,N=W*H,A=W/4,B=H/4;
using byte_t=unsigned char;
struct C {
 float r,g,b;
 C operator+(C o)const{return {r+o.r,g+o.g,b+o.b};}
 C operator-(C o)const{return {r-o.r,g-o.g,b-o.b};}
 C operator*(float k)const{return {r*k,g*k,b*k};}
 C operator*(C k)const{return {r*k.r,g*k.g,b*k.b};}
 float y() const{return r*.237f+g*.683f+b*.08f;}
};
inline float cl(float a){return min(1.f,max(0.f,a));}
inline float sm(float a){a=cl(a);return a*a*(3-2*a);}
inline float sq(float x){return x*x;}
inline C mix(C a,C b,float s){return a+(b-a)*s;}
inline C fetch(const byte_t*p,int i){p+=3*i;return {float(p[0]),float(p[1]),float(p[2])};}
inline C interp(const byte_t*p,float x,float y){
 x=min(W-1.001f,max(0.f,x));y=min(H-1.001f,max(0.f,y));
 int j=(int)y*W+(int)x; x-=int(x);y-=int(y);
 return mix(mix(fetch(p,j),fetch(p,j+1),x),mix(fetch(p,j+W),fetch(p,j+W+1),x),y);
}
inline byte_t quant(float v){return (byte_t)min(255.f,max(0.f,v+.5f));}
inline void put(byte_t*p,int i,C v){p+=i*3;p[0]=quant(v.r);p[1]=quant(v.g);p[2]=quant(v.b);}
inline float hash01(unsigned k){k^=k>>16;k*=0x7feb352d;k^=k>>15;k*=0x846ca68b;k^=k>>16;return float(k>>8)*(1.f/16777216);}
inline float noise(float u,float v){
 u+=1000;v+=1000;int x=u,y=v;unsigned q=x+y*3343;
 float t=sm(u-x),s=sm(v-y);
 return (hash01(q)*(1-t)+hash01(q+1)*t)*(1-s)+(hash01(q+3343)*(1-t)+hash01(q+3344)*t)*s;
}
inline float soft(float dx,float dy,float size){float d=(dx*dx+dy*dy)/(size*size);return 1.f/(1.f+d*(1.65f+d));}
inline C sample(const C* map,int x,int y){
 int i=min(A-2,x>>2),j=min(B-2,y>>2);float u=(x&3)*.25f,v=(y&3)*.25f;
 map+=j*A+i;
 return mix(mix(map[0],map[1],u),mix(map[A],map[A+1],u),v);
}
void blur(const C*src,C*tmp,C*dst,int r){
 float w=1.f/(2*r+1);
 for(int y=0;y<B;y++){
  auto p=src+y*A;C t=p[0]*float(r+1);
  for(int k=1;k<=r;k++)t=t+p[k];
  for(int x=0;x<A;x++){
   tmp[y*A+x]=t*w;
   t=t+p[min(A-1,x+r+1)]-p[max(0,x-r)];
  }
 }
 for(int x=0;x<A;x++){
  auto p=tmp+x; C t=p[0]*float(r+1);
  for(int k=1;k<=r;k++)t=t+p[k*A];
  for(int y=0;y<B;y++){
   dst[y*A+x]=t*w;
   t=t+p[min(B-1,y+r+1)*A]-p[max(0,y-r)*A];
  }
 }
}
constexpr C white={255,255,255},black={0,0,0};
constexpr C colors[]={{.18f,.83f,1.f},{1.f,.32f,.065f},{.6f,1.f,.26f}};
struct Light {float x,y,size,power,r,g,b;};
}
extern "C" void compose(int n,const byte_t*plate,const byte_t*fx,byte_t*output,const Light* lights,int count,const float* controls){
 const float ink=controls[0],paint=controls[1],light=controls[2],magic=controls[3],lens=controls[4],air=controls[5],camera=controls[6];
 bool wide=n<89||n>=446,close=n>=89&&n<269,sky=n>=269&&n<308,panels=n>=308&&n<363;
 bool action=n>=363&&n<442;
 int elem=n<149?0:n<209?1:2;
 vector<C> base(N),smap(A*B),skyfield(A*B),sun(A*B),near(A*B),far(A*B),tmp(A*B);
 const float shift=n<89?n*1.6f:n<149?(n-89)*1.3f:n<209?(n-149)*-1.4f:n<269?(n-209)*2.f:0;
 float scale=1,anchorX=960,anchorY=540;
 if(n<89){scale=1+.032f*sm(n/88.f);anchorX=810;anchorY=440;}
 if(close){
   int t=(n-89)%60;
   scale=1.012f+.037f*sm(t/59.f);
   anchorX=elem==0?1205:elem==1?740:846;
   anchorY=elem==0?410:elem==1?472:521;
 }
 if(action)scale=1.01f+.025f*sq(sin((n-365)*.156f));
 if(n>=446)scale=1.f+.052f*sq(cl((466-n)/19.f));
 scale=1+(scale-1)*camera;
 // Sky texture and lens exposure in 4-pixel cells, computed in world coordinates.
 for(int j=0;j<B;j++)for(int i=0;i<A;i++){
    int id=j*A+i; float x=i*4,y=j*4,u=x/W,v=y/H;
    float dx=x-shift*2.6f,dy=y+(elem==2&&close?-(n-209)*12.f:0)+.115f*x;
    float w=noise(dx*.0019f,dy*.006f)*.53f+noise(dx*.004f,dy*.013f)*.26f+noise(dx*.008f,dy*.02f)*.12f+noise(dx*.017f,dy*.044f)*.06f+noise(dx*.028f,dy*.08f)*.03f;
    float a=sm(.07f+v*.91f);
    C atmosphere=mix({19,37,98},{73,177,225},a);
    float wisps=sm((w-.49f)*4.8f)*sm((v+.16f)*1.3f);
    atmosphere=mix(atmosphere,{225,247,255},wisps*.37f);
    skyfield[id]=atmosphere;
    C rad={0,0,0};
    for(int k=0;k<count;k++){
      auto l=lights[k];float vx=x-l.x,vy=y-l.y;
      C color={l.r,l.g,l.b};
      float f=soft(vx,vy,l.size)+.24f*soft(vx,vy,l.size*2.34f);
      rad=rad+color*(f*l.power*.55f);
    }
    if(wide||close||sky){
       float sx=wide?1670-shift*2.5f:elem==0?2060:elem==1?113:433;
       float sy=wide?-284:elem==0?-85:elem==1?-383:(n-250)*16+51;
       float rx=x-sx,ry=y-sy;
       float angle=atan2f(rx,ry);
       float beam=sm((noise(24*angle+.001f*shift,2.8f)-.36f)*2)*.74f+.26f*noise(102*angle,4);
       float amt=wide?.19f:sky?.029f:elem==2?.19f:.10f;
       float power=(soft(rx,ry,870.f)*.58f+soft(rx,ry,1660.f)*(.35f*beam+.08f))*amt;
       rad=rad+C{255,239,181}*(power*air);
       if(close&&elem==2&&n>=240){
         float f=sm((n-240)*.06f);
         rad=rad+C{255,254,196}*(f*soft(rx,ry,182.f)*.32f);
       }
    }
    if(panels){
       int k=x<700-.27f*y?0:x<1195+.212f*y?1:2;
       int dt=n-308-k*4;
       float hit=dt>=0?.25f*sq(cl(1-dt/3.f)):0;
       float charge=sm((n-320)/17.f)*(1-sm((n-341)/13.f));
       rad=rad+colors[k]*((hit*(.3f+.7f*v)+charge*sq(v)*.44f)*255.f);
    }
    if(n>=446){
       float r=hypotf(x-808,(y-723)*1.15f);
       float t=n-448;float wave=soft(r-950*(1-expf(-max(0.f,t)*.233f)),0,111.f);
       rad=rad+C{154,232,255}*((.39f*wave+.12f)*cl(1-t*.061f));
    }
    sun[id]=rad;
 }

 for(int y=0;y<H;y++){
    float v=y/float(H);
    float left=696-.268f*y+3.3f*sin(y*.043f)+noise(.02f*y,n/2)*6.f;
    float right=1193+.21f*y+2.8f*sin(y*.053f)+noise(.025f*y,n/2)*6.f;
    for(int x=0;x<W;x++){
       int i=y*W+x;
       C raw=fetch(plate,i);
       float lum=raw.y();
       int k=x<left?0:x<right?1:2;
       float ridge=0, edge=0;
       C flat=raw;
       if(!sky && x>=3&&x<W-3&&y>=3&&y<H-3){
          C a=fetch(plate,i+1), b=fetch(plate,i-1), c=fetch(plate,i+W), d=fetch(plate,i-W);
          C avg=(a+b+c+d)*.25f;
          float dev=avg.y()-lum;
          float ring=(fetch(plate,i+3)+fetch(plate,i-3)+fetch(plate,i+W*3)+fetch(plate,i-W*3)).y()*.25f-lum;
          // Split dark brush lines from the body colour with two local radii.
          edge=cl(abs(ring)*.048f);
          ridge=sm((dev*.55f+ring*.45f-1.6f)*.037f);
          flat=mix(raw,avg,.56f*(1-cl(abs(dev)/6)));
          flat=flat+(raw-avg)*(.27f*edge);
       }
       float bg=sm((raw.b-raw.g-16)/23.f)*sm((raw.b-raw.r-24)/38.f);
       C c=flat;
       if(close||sky){
          float density=sky?.31f:elem==1?.41f:.64f;
          if(sky)density*=.55f;
          c=mix(c,sample(skyfield.data(),x,y),paint*bg*density*cl((203.f-raw.g)/68.f));
       }
       // Three cel palettes, preserving the bright skin tones and paper whites.
       float Y=c.y(),mid=cl(Y/255),low=1-mid;
       C chroma=c-C{Y,Y,Y};
       c=c+chroma*((wide?.23f:action?.092f:.161f)*paint);
       float value=(mid-.48f)*min(1.f,mid*7.f)*low;
       c=c+C{1,1,1}*(value*(wide?72.f:52.f)*paint);
       c=c+(C{5,2,15}*(low*low)+C{6,3,-3}*(mid*mid))*paint;
       if(close||wide){
          float blue=sm((raw.g-raw.r-11)*.038f)*sm((raw.g-raw.b+10.f)*.05f);
          float red=sm((raw.r-raw.g-40)*.025f)*sm((raw.r-raw.b-34)*.018f);
          float green=sm((raw.g-raw.r-4)*.045f)*sm((raw.g-raw.b-9)*.044f);
          c=c+(C{-14,7,9}*blue+C{12,-5,6}*red+C{-1,9,-5}*green)*(paint*cl(Y*.012f));
       }
       C line=wide?C{18,29,40}:C{11,14,29};
       if(panels){
          line=colors[k]*10.f+C{5,2,8};
          float e=min(1.f,cl((n-305-k*4)*.4f));
          c=c+colors[k]*(sq(low)*19.f*paint*e);
          // Hand-inked diagonal boundaries, dissolved before the burst.
          float dist=min(abs(x-left),n>=312?abs(x-right):1e4f);
          float amount=sm((363-n)*.2f)*sm((14.5f-dist)*.4f);
          c=mix(c,line,amount);
       }
       c=mix(c,line,ridge*ink*(wide?.16f:action?.23f:.34f)*sm((183.f-lum)/53.f));
       C s=sample(sun.data(),x,y)*light;
       if(close && elem==2 && n>=244) s=s*(1.f-.76f*sm((n-244)*.2f)*(1.f-bg));
       C sparks=fetch(fx,i)*magic;
       c=c+(white-c)*s*(1.f/255);
       c=c+(white-c)*sparks*(1.f/255.f);
       c=c+sparks*.096f;
       base[i]=c;
       float h=sm((c.y()-171.f)/83.f);
       float m=sm((max(c.r,max(c.g,c.b))-209)/52.f);
       float power=close?.39f:action?.51f:wide?.22f:sky?.27f:.38f;
       C bloom=c*((h*.45f+m*.55f)*power)+sparks*2.1f;
       smap[(y>>2)*A+(x>>2)]=smap[(y>>2)*A+(x>>2)]+bloom*(1.f/16.f);
    }
 }
 blur(smap.data(),tmp.data(),near.data(),2);
 blur(near.data(),tmp.data(),smap.data(),6);
 blur(smap.data(),tmp.data(),far.data(),11);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    int i=y*W+x;
    C c=base[i];
    C f=sample(near.data(),x,y)*.43f+sample(far.data(),x,y)*.64f;
    float corner=cl(sq((x-960.f)/1180)+sq((y-540.f)/784));
    c=c+(white-c)*f*(.0036f*lens);
    c=c*(1.f-lens*.073f*corner*corner);
    float grain=(hash01(i+(n/2)*26177)-.5f)*2.35f*lens;
    put(output,i,c+C{grain,grain,grain});
 }
 // Registration of the plate and lights is locked. Each panel gets a separate
 // optical center and a short lived kick timed to the corresponding transient.
 if(scale==1.f&&!panels)return;
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
   float ax=anchorX,ay=anchorY,z=scale;
   if(panels){
      float d1=x-696+y*.268f,d2=x-1193-y*.21f;
      int k=d1<0?0:d2<0?1:2;
      int dt=n-308-k*4;
      ax=k==0?251:k==1?986:1594;ay=493;
      float amount=dt<0?0:cl((363-n)/4.f)*(.017f+.05f*sq(cl((4-dt)/4.f))+.024f*sm((n-315)*.045f));
      z=1+camera*amount*sm((min(abs(d1),abs(d2))-34.f)/188.f);
   }
   base[y*W+x]=interp(output,(x-ax)/z+ax,(y-ay)/z+ay);
 }
 for(int i=0;i<N;i++)put(output,i,base[i]);
}

