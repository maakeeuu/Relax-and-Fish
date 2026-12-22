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
float4 _View, _Cycle, _Ocean, _Hook;
float _Deluxe, _Zone, _Calm;

float4 vert(uint id:SV_VertexID):SV_POSITION
{
    return float4(id==1 ? 3:-1,id==2 ? 3:-1,0,1);
}

float hash(float2 p){
    float3 q=frac(p.xyx*float3(.1031,.1030,.0973));
    q+=dot(q,q.yzx+33.33);
    return frac((q.x+q.y)*q.z);
}
float sq(float z){return z*z;}
float ribbon(float x,float width){return saturate(1-abs(x)/width);}
float mirrorPixel(float x,float w){
    return w-.5-abs(frac((x+.5)/w*.5)*w*2-w);
}
float2 uv(float2 p,float w){
    return float2((p.x+.5)/w,1-(p.y+.5)/270.);
}
float4 sampleArt(sampler2D t,float2 u){
    float4 a=tex2Dlod(t,float4(u,0,0));
    return float4(LinearToGammaSpace(a.rgb),a.a);
}
float3 beamColour(float night){
    float3 moon=_Cycle.w==0?float3(1,.35,.21):float3(.72,.86,1);
    float3 sun=_Zone>=5 ? float3(1,.79,.69) : float3(1,.78,.42);
    return lerp(sun,moon,night);
}
float3 skyGrade(float3 c, float night,float sun){
    float l=dot(c,float3(.3,.55,.15));
    float3 moonlight=lerp(float3(.028,.057,.16),float3(.34,.43,.65),l*l);
    moonlight=lerp(moonlight,c*float3(.67,.72,.95),_Zone>=5?.74:.18);
    if(_Cycle.w==0) moonlight*=float3(1.54,.66,.72);
    return lerp(c*float3(1,.865+.135*sun,.825+.175*sun),moonlight,night);
}

// Planet centres are in the sky layer's own pixel coordinates.
float3 corona(float2 s,float t){
    float3 orb=float3(199,55,46);
    float3 hue=float3(.54,.65,1);
    if(_Zone==6){orb=float3(184,52,42);hue=float3(1,.52,.21);}
    if(_Zone==7){orb=float3(372,66,34);hue=float3(1,.26,.4);}
    if(_Zone==8){orb=float3(228,47,19);hue=float3(.23,.87,1);}
    if(_Zone==9){orb=float3(199,54,30);hue=float3(1,.49,.21);}
    float2 v=s-orb.xy;
    float d=length(v);
    float edge=d-orb.z;
    float3 c=hue*(.14*exp(-abs(edge)*.09)+.09*exp(-abs(edge)*.024))*smoothstep(-6,0,edge);
    c+=hue*.17*ribbon(edge-1,2.1)*saturate(.6+v.x*.017-v.y*.013);
    if(_Zone==6||_Zone==9){
        float r=length(float2(v.x,(v.y+v.x*.22)*6.67));
        float r0=_Zone==6?101:71;
        float phase=t*.51;
        float arc=sin(dot(float2(sin(phase),cos(phase)),v)*.071);
        float mask=max(step(0,edge),step(0,v.y+v.x*.22));
        c+=hue*mask*ribbon(r-r0,13)*(.08+.075*arc);
    }
    return c;
}
float3 sky(float2 p,float2 solar,float night,float daylight){
    float t=_Cycle.y;
    float2 s=p+float2(round(_View.x*.032+sin(t*.023)*11-13),0);
    s.x=mirrorPixel(s.x,480);
    float3 c=skyGrade(sampleArt(_sky,uv(s,480)).rgb,night,daylight);
    float2 v=p-solar;
    float d=length(v);
    float radius=(_Zone>=5?7:13)+night;
    float3 light=beamColour(night);
    float3 disc=lerp(float3(1,.98,.79),_Cycle.w==0?float3(1,.48,.28):float3(.92,.97,1),night);
    c+=light*.27*exp(-abs(d-radius)*.05);
    if(d<radius){
        c=disc;
        if(_Deluxe>.5){
            float m=saturate(v.y/radius*.5+.5);
            c-=float3(.015,.055,.13)*(m*m)*(1-night);
            float lunar=step(length(v+float2(5,-3)),3)+step(length(v-float2(2,5)),2)+step(length(v-float2(5,1)),1);
            c-=night*lunar*float3(.09,.083,.045);
        }
    }
    float st=hash(floor(s));
    if(st>.997&&d>radius+1)c+=night*(.48+.21*sin(t*1.65+st*52135));
    [branch] if(_Deluxe>.5){
        if(_Zone>=5)c+=corona(s,t);
        if(_Zone==4||_Zone==8){
            float a=s.y-37-12*sin(s.x*.036+t*.16)-6*sin(s.x*.061-t*.24);
            float bands=.52+.28*sin(s.x*.21+t*.32)+.2*sin(s.x*.55-t*.47);
            c+=float3(.14,.92,.79)*bands*(.23*exp(-abs(a)*.09)+.09*exp(-abs(a-18)*.13));
        }
        // A faint arc of scattered light and the horizontal haze at the horizon.
        float shaft=sin(v.x*.055+v.y*.045+t*.19)*.5+.5;
        c+=light*exp(-d*.014)*(.067+sq(shaft)*.044);
        c+=light*ribbon(v.y,5)*exp(-abs(v.x)*.032)*.076;
        c+=light*sq(saturate((p.y-76)*.014))*.055;
    }
    return saturate(c);
}
float2 edgeWind(float2 b){
    float w=saturate((109-b.y)/54)*(1-_Calm);
    float t=_Cycle.y;
    // Keep walls, the jetty and roofs grounded while higher branches shift.
    float wave=sin(t*.84+b.x*.038)+.39*sin(t*1.43+b.y*.09+b.x*.015);
    return float2(round(w*wave*(.9+.68*_Deluxe)),0);
}
float3 shore(float2 p,float night,float daylight,float2 solar,bool reflected){
    float t=_Cycle.y;
    float2 cam=float2(_View.x,0);
    float2 b=p+cam;
    float2 distant=p+floor(cam*.3);
    distant.x=mirrorPixel(distant.x,960);
    float4 farArt=sampleArt(_far,uv(distant,960));
    float3 light=beamColour(night);
    float3 c=sky(p,solar,night,daylight);
    float3 horizon=skyGrade(farArt.rgb,night,daylight);
    float sunHaze=saturate(1-length((p-solar)*float2(.0046,.011)));
    horizon+=light*sunHaze*sunHaze*(.11-.052*night);
    c=lerp(c,horizon,farArt.a);
    float4 nearArt=0;
    float4 lamp=0;
    if(b.x>=0&&b.x<1200){
        float2 n=uv(b+edgeWind(b),1200);
        nearArt=sampleArt(_near,n);
        lamp=sampleArt(_lit,n);
        float3 o=lerp(nearArt.rgb*float3(1,.91+.09*daylight,.86+.14*daylight),
            nearArt.rgb*float3(.42,.51,.75)+float3(.024,.024,.078),night);
        float2 toward=float2(sign(solar.x-p.x),-1);
        float rim=1-tex2Dlod(_near,float4(n+toward*float2(1./1200.,-1./270.),0,0)).a;
        o+=light*rim*(.12+.11*_Deluxe)*(.65+.35*sunHaze);
        float intensity=.975+.025*sin(t*3.1+floor(b.x/31));
        o+=lamp.rgb*lamp.a*night*.31;
        c=lerp(c,o,nearArt.a);
        c=lerp(c,lamp.rgb,saturate(lamp.a*(.22+.78*night)*intensity));
        c+=float3(1,.58,.25)*lamp.a*(.13+.32*night);
    }
    [branch] if(_Deluxe>.5 && !reflected){
        // Integrate light through gaps in the canopy. Nearby leaves interrupt each shaft.
        float2 toward=solar-p;
        float shafts=0;
        if(b.x<1080 && p.y>20){
            float2 dir=toward*rsqrt(max(1,dot(toward,toward)));
            float falloff=1;
            [unroll] for(int i=1;i<=12;i++){
                float2 q=b+floor(dir*(i*(2.5+.47*i)));
                float mask=tex2Dlod(_near,float4(uv(q,1200),0,0)).a;
                falloff*=1-.56*mask;
                shafts+=falloff;
            }
            float w=p.x+p.y*.63+4*sin(t*.4+p.y*.033);
            float streak=.5+.3*sin(w*.102+t*.32)+.2*sin(w*.20+t*.21);
            float sunbeam=shafts*(.004+.008*sq(streak))*saturate(1-night*.74);
            float coverage=smoothstep(20,66,p.y)*(1-smoothstep(911,1080,b.x));
            c+=light*sunbeam*lerp(1,.44,nearArt.a)*coverage;
        }
        float mist=sin(b.x*.018+t*.35)*2+sin(b.x*.052-t*.29)*1.5;
        c+=light*.078*(1-nearArt.a)*ribbon(p.y-167+mist,16);
        // Amber pools on the planks stay anchored to the lamp posts.
        float2 q=float2(min(abs(b.x-822),abs(b.x-951)),b.y-166);
        float pool=exp(-dot(q*q,float2(.0013,.0080)));
        c+=float3(1,.56,.14)*pool*(.092+.28*night)*nearArt.a;
        float moteId=floor(b.x/42);
        float seed=hash(float2(moteId,8));
        float2 at=float2(moteId*42+20+sin(seed*91+t*.64)*14,105+seed*55+cos(seed*42+t*.48)*11);
        float2 dv=b-floor(at);
        float flash=.5+.5*sin(seed*184+t*1.24);
        float lum=exp(-dot(dv,dv)*.09)*.15+(dot(dv,dv)<.5?.7:0);
        c+=float3(1,.92,.42)*lum*flash*(.5+.5*night);
    }
    return saturate(c);
}

// Integrate thin wavelets in pixel space, preserving only a little of the shore's colour.
float3 water(float2 p,float z,float night,float daylight,float2 solar){
    float t=_Cycle.y;
    float w=p.x+_View.x;
    float row=hash(float2(p.y,7));
    float wave=sin(z*.69+t*1.17+sin(w*.035+z*.17+t*.47))*.53
              +sin(w*.102+z*2.7+t*.74)*.24+row*.67-.335;
    float ripple=sin(w*.047+z*.57-t*.86+wave*1.2);
    float3 light=beamColour(night);
    float3 deep=_Ocean.rgb*float3(.43,.50,.66)+float3(.05,.037,.086);
    float3 sea=lerp(_Ocean.rgb+float3(.33,.21,.122),deep,
        saturate(.12+z*.009+wave*.073+ripple*.026));
    sea*=lerp(float3(1,1,1),float3(.43,.50,.70),night);
    float2 src=float2(p.x+floor(wave*(2+.088*z)),min(183,183-floor(z*1.12+wave*2)));
    float3 mirrored=shore(src,night,daylight,solar,true);
    if(src.x>=0&&src.x<480){
        float4 player=sampleArt(_cast,uv(src,480));
        mirrored=lerp(mirrored,player.rgb,player.a);
    }
    float3 c=lerp(sea,mirrored,.405-.185*saturate(z/75));
    float beam=saturate(1-abs(p.x-solar.x+wave*23+ripple*4)/(20+z*.45));
    float glitter=hash(float2(floor(w/(4+row*6)+wave*.36),p.y));
    float rim=smoothstep(.35,.91,wave);
    float hot=step(.51,glitter)*(.32+.68*rim);
    c+=light*beam*beam*(.23+hot*.67)*(1-night*.47);
    c+=float3(.105,.14,.132)*rim;
    if(glitter>.968&&wave>.34)c+=.20;
    if(z<2)c+=.15*row;
    if(_Hook.z>0){
        float elapsed=1-_Hook.z/.6;
        float dst=length(float2(p.x-_Hook.y,z*3));
        c+=float3(.58,.88,.92)*(1-elapsed)*ribbon(dst-elapsed*49,2.1);
    }
    [branch] if(_Deluxe>.5){
        float lampX=min(abs(w-822+wave*11),abs(w-951+wave*11));
        float amber=sq(ribbon(lampX,9+z*.12))*ribbon(z-36,53);
        c+=float3(1,.51,.21)*amber*night*(.23+.46*hot);
        float micro=sin(w*.041+z*.087+t*.6)+sin(z*.39+w*.067-t*1.13);
        float bars=ribbon(micro+sin(w*.082+t*.87)+wave*1.51, .12);
        c+=float3(.12,.22,.21)*bars*(.36+.64*beam);
        float3 tint=_Zone<5?float3(.53,.73,.77):float3(.91,.58,.81);
        c+=tint*sq(saturate(.6*ripple+.49*wave))*(.12+.09*night);
        // Brief, sparse glints with a one-pixel core on the sun path.
        float2 cell=floor(float2(w/31,z/12));
        float r=hash(cell);
        float2 centre=cell*float2(31,12)+float2(5+r*20,3+hash(cell+7)*6);
        float2 delta=abs(float2(w,z)-floor(centre));
        float spark=smoothstep(.84,1,sin(t*(.95+.62*r)+r*186));
        float arms=step(0,max(min(.1-delta.x,1.1-delta.y),min(.1-delta.y,2.1-delta.x)));
        c+=lerp(light,tint,.31)*arms*spark*(.22+.67*beam);
        if(_Zone>=5){
            float d=abs(wave*.67+ripple+.5*sin(z*.128+w*.061+t*.39));
            c+=tint*sq(saturate(1-d*2.85))*.095;
        }
    }
    return c;
}

float3 causticLight(float2 u,float t,float z,float bright){
    // Several crossed wave trains fold the light into a moving web under the surface.
    float2 v=u*float2(.048,.116);
    v+=float2(.79*sin(v.y*.73+t*.32)+.28*sin(v.x*1.55-t*.45),.65*sin(v.x*.77-t*.27));
    float a=sin(v.x+t*.56)+sin(v.y-v.x*.34-t*.42)+.47*sin(v.x*1.33+v.y*1.13-t*.24);
    float b=cos(v.y*.72+t*.36)+sin(v.x*.79+t*.52)+.35*cos(v.y*1.7-v.x*1.18+t*.32);
    float lattice=min(abs(a),abs(b));
    float filaments=sq(saturate(1-lattice*3.1))+.23*sq(saturate(1-lattice*1.2));
    return float3(.32,.68,.69)*filaments*bright*(.33*exp(-z*.012)+.034);
}
float3 bubbles(float2 u,float t,float size){
    float2 sc=float2(49,62)*size;
    float2 q=(u+float2(1,t*(8+size*5)))/sc;
    float2 tile=floor(q);
    float n=hash(tile);
    float2 at=float2(.19+n*.62+.06*sin(n*67+t*.86),.2+.6*hash(tile+5));
    float2 d=floor((frac(q)-at)*sc);
    float rad=n>.8?2:1;
    float high=step(dot(d,d),sq(rad+.24));
    float low=step(dot(d,d),sq(rad-.52));
    float rim=(high-low)*.24+step(dot(d-float2(0,-rad),d-float2(0,-rad)),.2)*.43;
    return float3(.61,.92,1)*rim*step(.54,n);
}
float3 dive(float2 p,float z,float night){
    float t=_Cycle.y;
    float2 u=float2(p.x+_View.x,z);
    float a=u.x+z*.26+sin(z*.013+t*.74)*3;
    float width=sin(a*.035+t*.53)*.48+sin(a*.071+t*.66)*.27+sin(a*.136-t*.36)*.25;
    float ray=sq(saturate(width*.54+.5));
    float visible=1;
    if(_Ocean.a>0)visible=tex2Dlod(_rays,float4((p+.5)/float2(480,270),0,0)).r;
    float bright=exp(-max(0,z)*.00265)*(1-night*.48);
    float3 c=lerp(float3(.047,.132,.231)+_Ocean.rgb*.175,_Ocean.rgb,bright*.83);
    float3 sunTint=lerp(float3(.34,.48,.41),float3(.29,.44,.53),night);
    if(_Zone>=5)sunTint=lerp(sunTint,_Ocean.rgb+float3(.28,.18,.17),.54);
    c+=sunTint*(ray*visible*.75+exp(-z*.012)*.92)*(bright*.91+.05);
    float2 r=float2((p.x+.5)/480,1-frac((z+.5)/540.0));
    float4 reef=sampleArt(_reef,r);
    [branch] if(_Deluxe>.5){
        float beamlet=sq(saturate(.45+.42*sin(a*.155+t*.67)+.24*sin(a*.259-t*.43)));
        float shaft=sin(a*.057-t*.34)*.5+.5;
        c+=sunTint*(beamlet*.36+shaft*.13)*visible*bright;
        c+=causticLight(u,t,z,bright)*visible;
        // A deeper reef scrolls more slowly than the near wall.
        float2 distant=float2((p.x-240)*.48+240,frac((z*.52+135)/540.0));
        float2 dr=float2((distant.x+sign(p.x-240)*119)/480,1-distant.y);
        float4 ledge=sampleArt(_reef,dr);
        float edge=saturate((abs(p.x-240)-69)*.009);
        c=lerp(c,ledge.rgb*_Ocean.rgb*.9+c*.31,ledge.a*edge*.46);
        float3 coral=reef.rgb;
        float2 upper=r+float2(1./480,2./540);
        float crest=1-tex2Dlod(_reef,float4(upper,0,0)).a;
        reef.rgb+=float3(.30,.66,.61)*crest*(.27+.54*bright);
        reef.rgb+=coral*(.27+.14*sin(t*.71+p.x*.25+z*.073))*step(.45,max(coral.g,coral.r));
    }
    c=lerp(c,reef.rgb*(.66+.34*bright),reef.a*.88);
    if(hash(floor(u+float2(sin(t*.41+z*.01)*4,t*3)))>.998)c+=bright*.3+.1;
    if(_Deluxe>.5){
        c+=bubbles(u,t,.96)*(.42+.23*bright);
        float micro=hash(floor(float2(u.x+sin(t*.72+z*.024)*6,z+t*6)));
        if(micro>.997)c+=float3(.48,.91,1)*(.21+.35*ray);
        if(z<46)c+=float3(.44,.8,.82)*ribbon(sin(u.x*.064+t)+sin(z*.8+u.x*.041-t*.75),.18)*exp(-z*.083)*.39;
    }
    if(_Hook.z>0){
        float elapsed=1-_Hook.z/.6;
        float dst=length(float2(p.x-_Hook.x,z*2));
        c+=float3(.59,.87,.91)*(1-elapsed)*ribbon(dst-elapsed*53,2.6);
    }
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
    float daylight=saturate(day);
    float2 solar=float2(322-_View.x*.031+sin(t*.005)*36,126-abs(day)*88);
    if(_Zone==7)solar.x-=72;
    float z=p.y+_View.y-184;
    float3 c;
    [branch] if(z<0)c=shore(p+float2(0,_View.y),night,daylight,solar,false);
    else if(_Cycle.z>0)c=dive(p,z,night);
    else c=water(p,z,night,daylight,solar);
    float2 actorUV=uv(p,480);
    float4 m=sampleArt(_cast,actorUV);
    float3 actor=m.rgb*lerp(1,float3(.86,.87,1),night);
    if(_Deluxe>.5){
        float2 offset=float2(p.x<solar.x?1:-1,1)/float2(480,270);
        float back=tex2Dlod(_cast,float4(actorUV+offset,0,0)).a;
        float border=m.a*(1-back);
        actor+=beamColour(night)*border*.125;
        if(_Cycle.z>0){
            float shadow=tex2Dlod(_cast,float4(actorUV+float2(1./480,2./270),0,0)).a;
            c*=1-shadow*.18;
        }
        float2 n=(p-float2(240,135))/float2(240,135);
        c*=1-.083*sq(saturate(dot(n,n)*.65));
    }
    c=lerp(c,actor,m.a);
    return float4(GammaToLinearSpace(saturate(c)),1);
}
ENDHLSL
}
}
}
