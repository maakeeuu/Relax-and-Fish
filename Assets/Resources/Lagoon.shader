Shader "Willow/Lagoon"
{
SubShader {
Pass {
ZTest Always ZWrite Off Cull Off
HLSLPROGRAM
#pragma vertex vert
#pragma fragment frag
#pragma target 4.5
#include "UnityCG.cginc"
sampler2D _sky, _far, _near, _lit, _reef, _cast, _rays;
float4 _View, _Cycle, _Ocean;
float4 vert(uint id:SV_VertexID):SV_POSITION
{
    return float4(id==1 ? 3:-1,id==2 ? 3:-1,0,1);
}
float hash(float2 p){
    float3 q=frac(p.xyx*float3(.1031,.1030,.0973));
    q+=dot(q,q.yzx+33.33);
    return frac((q.x+q.y)*q.z);
}
float2 uv(float2 p,float w){
    return float2((p.x+.5)/w,1-(p.y+.5)/270.);
}
float4 sampleArt(sampler2D t,float2 u){
    float4 a=tex2Dlod(t,float4(u,0,0));
    return float4(LinearToGammaSpace(a.rgb),a.a);
}
float3 skyGrade(float3 c, float night,float sun){
    float l=dot(c,float3(.3,.55,.15));
    float3 moonlight=lerp(float3(.03,.055,.18),float3(.30,.39,.61),l*l);
    if(_Cycle.w==0) moonlight*=float3(1.7,.58,.67);
    return lerp(c*float3(1,.84+.16*sun,.79+.21*sun),moonlight,night);
}
float3 shore(float2 p,float night,float daylight,float2 solar){
    float t=_Cycle.y;
    float2 cam=float2(_View.x,0);
    float2 s=p+cam*float2(.055,0)+float2(sin(t*.017)*13-16,0);
    float3 c=skyGrade(sampleArt(_sky,uv(s,480)).rgb,night,daylight);
    float st=hash(floor(s));
    if(st>.997)c+=night*(.66+.26*sin(t*2+st*52135));
    float d=distance(p,solar);
    float3 light=lerp(float3(1,.97,.74),_Cycle.w==0?float3(1,.34,.21):float3(.95,.94,1),night);
    c+=light*.33*exp(-d*.047);
    if(d<14)c=light;
    float4 f=sampleArt(_far,uv(p+floor(cam*.3),960));
    c=lerp(c,skyGrade(f.rgb,night,daylight),f.a);
    float2 b=p+cam;
    if(b.x>=0 && b.x<1200){
        float2 n=uv(b,1200);
        float4 a=sampleArt(_near,n), l=sampleArt(_lit,n);
        c=lerp(c,lerp(a.rgb*float3(1,.90+.10*daylight,.84+.16*daylight),a.rgb*float3(.41,.5,.75)+float3(.025,.025,.08),night),a.a);
        c=lerp(c,l.rgb,l.a*(.22+.78*night)*(.96+.04*sin(t*4.3)));
    }
    return c;
}
float3 water(float2 p,float z,float night,float2 solar){
    float t=_Cycle.y;
    float w=p.x+_View.x;
    float row=hash(float2(p.y,7));
    float a=sin(z*1.14+t*1.71+sin(w*.064+z*.37+t))*.54+sin(w*.21+z*2.7+t*.74)*.21+row-.5;
    float3 deep=_Ocean.rgb*float3(.54,.55,.71)+float3(.04,.035,.07);
    float3 sea=lerp(_Ocean.rgb+float3(.40,.27,.15),deep,saturate(.17+z*.009+a*.07));
    sea*=lerp(float3(1,1,1),float3(.43,.50,.70),night);
    float2 src=float2(p.x+floor(a*(2+.088*z)),183-floor(z*1.12+a*2));
    float3 mirrored=shore(src,night,saturate(sin(_Cycle.x*.00436)),solar);
    float4 player=sampleArt(_cast,uv(src,480));
    mirrored=lerp(mirrored,player.rgb,player.a);
    float3 c=lerp(sea,mirrored,.38-.13*saturate(z/75));
    float beam=saturate(1-abs(p.x-solar.x+a*31)/(25+z*.54));
    float glitter=hash(float2(floor(w/6+a),p.y));
    c+=float3(1,.83,.57)*beam*beam*(.23+step(.61,glitter)*.48)*(1-night*.55);
    c+=float3(.12,.15,.13)*smoothstep(.59,.87,a);
    if(glitter>.945 && a>.24)c+=.36;
    if(z<2)c+=.12*row;
    return c;
}
float3 dive(float2 p,float z,float night){
    float t=_Cycle.y;
    float2 u=p+float2(_View.x,z-p.y);
    float a=u.x+z*.26+sin(z*.013+t)*3;
    float width=sin(a*.035+t*.53)*.48+sin(a*.071+t*.66)*.27+sin(a*.136-t*.36)*.25;
    float ray=pow(saturate(width*.54+.5),2);
    if(_Ocean.a>0)ray*=tex2Dlod(_rays,float4((p+.5)/float2(480,270),0,0)).r;
    float bright=exp(-max(0,z)*.00265)*(1-night*.48);
    float3 c=lerp(float3(.045,.126,.22)+_Ocean.rgb*.16,_Ocean.rgb,bright*.83);
    c+=float3(.28,.44,.4)*(ray*.8+exp(-z*.012))*(bright*.95+.05);
    float2 r=float2((p.x+.5)/480,1-frac((z+.5)/540.0));
    float4 reef=sampleArt(_reef,r);
    c=lerp(c,reef.rgb*(.6+.4*bright),reef.a*.86);
    if(hash(floor(u+float2(sin(t*.41+z*.01)*4,t*3)))>.998)c+=bright*.3+.1;
    return c;
}
float4 frag(float4 pos:SV_POSITION):SV_Target {
    float2 extent=_View.zw;
    pos.y=extent.y-pos.y;
    float factor=min(extent.x/480,extent.y/270);
    float2 p=floor((pos.xy-extent*.5)/factor+float2(240,135));
    if(any(p<0)||p.x>=480||p.y>=270)return float4(.008,.015,.022,1);
    float t=_Cycle.x;
    float day=sin(t<720?t*.00436332:(t-720)*.006545+3.14159);
    float night=1-smoothstep(-.23,.20,day);
    float2 solar=float2(322-_View.x*.031+sin(t*.005)*36,126-abs(day)*88);
    float z=p.y+_View.y-184;
    float3 c;
    if(z<0)c=shore(p+float2(0,_View.y),night,saturate(day),solar);
    else if(_Cycle.z>0)c=dive(p,z,night);
    else c=water(p,z,night,solar);
    float4 m=sampleArt(_cast,uv(p,480));
    c=lerp(c,m.rgb*lerp(1,float3(.86,.87,1),night),m.a);
    return float4(GammaToLinearSpace(saturate(c)),1);
}
ENDHLSL
}
}
}
