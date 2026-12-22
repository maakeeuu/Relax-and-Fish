using System;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using static UnityEngine.Mathf;

namespace Relax
{
    [Serializable]
    sealed class CoastPass:CustomPass
    {
        public Material mat;
        protected override void Execute(CustomPassContext ctx){
            if(!mat)return;
            ctx.cmd.DrawProcedural(Matrix4x4.identity,mat,0,MeshTopology.Triangles,3);
        }
    }

    sealed partial class Jetty
    {
        class Sheet {
            public Texture2D t;
            public Color32[] pixels;
            public int w,h,stride,rows;
            public Sheet(string name,int width,int height){
                t=Resources.Load<Texture2D>("Sprites/"+name);
                pixels=t.GetPixels32();w=width;h=height;stride=t.width;rows=t.height;
            }
        }
        Material sea;
        Texture2D canvas;
        Sheet hero,icons,fish,rods;
        Texture2D pointer;
        Color32[] dots=new Color32[480*270];
        int loaded=-1;
        static readonly string[] layers={"sky","far","near","lit","reef"};
        static readonly string[] oceans={"207986","267785","146e70","206481","5c98a9","514894","643d6a","93345b","288497","393777"};
        static readonly int[] handX={27,27,27,27,25,26,28,29,28,27,28,27,23,30,33,32,31,28,26};
        static readonly int[] handY={26,26,25,26,26,27,25,24,26,26,25,21,17,18,23,28,27,22,20};
        static readonly Color32[] dyes={RGB(0xffbb33),RGB(0x99ec40),RGB(0xb4ffff),RGB(0x17ed84),RGB(0x69beff),RGB(0xfc3357),RGB(0x51ffcf),RGB(0xfeb0ff),RGB(0x9951ec),RGB(0x4f358e),RGB(0xfffcd0)};
        static Color32 RGB(int c,int a=255)=>new Color32((byte)(c>>16),(byte)(c>>8),(byte)c,(byte)a);
        void InitView(){
            var camera=gameObject.AddComponent<Camera>();
            camera.orthographic=true;
            camera.cullingMask=0;
            camera.allowMSAA=false;
            var data=gameObject.AddComponent<HDAdditionalCameraData>();
            data.clearColorMode=HDAdditionalCameraData.ClearColorMode.Color;
            data.antialiasing=HDAdditionalCameraData.AntialiasingMode.None;
            var v=gameObject.AddComponent<CustomPassVolume>();
            v.injectionPoint=CustomPassInjectionPoint.AfterPostProcess;
            v.isGlobal=true;
            sea=new Material(Resources.Load<Shader>("Lagoon"));
            v.customPasses.Add(new CoastPass{mat=sea,name="Lagoon",targetColorBuffer=CustomPass.TargetBuffer.Camera,targetDepthBuffer=CustomPass.TargetBuffer.None});
            canvas=new Texture2D(480,270,TextureFormat.RGBA32,false){filterMode=FilterMode.Point};
            sea.SetTexture("_cast",canvas);
            hero=new Sheet("hero",40,40);icons=new Sheet("icons",24,24);fish=new Sheet("fish",48,32);
            rods=new Sheet("rods",64,48);
            pointer=Resources.Load<Texture2D>("Sprites/pointer");
        }
        void Dot(int x,int y,Color32 c){
            if((uint)x<480&&(uint)y<270)dots[x+(269-y)*480]=c;
        }
        void Line(float x,float y,float a,float b,Color32 c){
            int n=Max(1,CeilToInt(Max(Abs(x-a),Abs(y-b))));
            for(int i=0;i<=n;i++)Dot(RoundToInt(Lerp(x,a,i/(float)n)),RoundToInt(Lerp(y,b,i/(float)n)),c);
        }
        static Color32 Dye(Color32 c,int dye,int x,int y,float t){
            if(dye<0||c.a==0||c.r+c.g+c.b<115)return c;
            Color32 tint=dyes[dye];
            if(dye==6||dye==7||dye==8)tint=Color.HSVToRGB(Repeat(.5f+x*.016f+y*.027f+dye*.19f+t*.07f,1),.62f,1);
            float lum=Max(c.r,Max(c.g,c.b))/255f;
            float b=Repeat(x+y-t*18,23)<2?.22f:0;
            return new Color32((byte)Min(255,tint.r*lum+b*255+c.r*.12f),(byte)Min(255,tint.g*lum+b*255+c.g*.12f),(byte)Min(255,tint.b*lum+b*255+c.b*.12f),(byte)(dye==2?190:c.a));
        }
        void Stamp(Sheet s,int col,int row,float x,float y,float size=1,bool flip=false,int dye=-1,float opacity=1,bool swim=false){
            int w=Max(1,RoundToInt(s.w*size)),h=Max(1,RoundToInt(s.h*size));
            int left=RoundToInt(x)-w/2, bottom=269-RoundToInt(y)-h/2+1;
            if(left>=480||left+w<0||bottom+h<=0||bottom>=270)return;
            int start=col*s.w+(s.rows-(row+1)*s.h)*s.stride;
            for(int i=0;i<w;i++){
                int v=i*s.w/w;
                int a=left+(flip?w-1-i:i);
                if((uint)a>=480)continue;
                int motion=swim&&v<16?RoundToInt((16-v)*.1f*Sin(anim*6+col)):0;
                for(int j=0;j<h;j++){
                    int b=bottom+j+motion;
                    if((uint)b>=270)continue;
                    var c=s.pixels[start+v+(j*s.h/h)*s.stride];
                    if(c.a==0)continue;
                    if(dye>=0)c=Dye(c,dye,i,j,anim);
                    c.a=(byte)(c.a*opacity);
                    dots[a+b*480]=c;
                }
            }
        }
        void DrawCatch(Catch c,float x,float y,float scale,bool left,float opacity){
            if(!c.IsFish){Stamp(icons,Book.Items[c.item].icon,0,x,y,scale,false,-1,opacity);return;}
            var spec=Book.Fish[c.species];
            if(wet&&spec.rarity>=3&&scale>.57f&&y>-24&&y<294){
                int count=2+spec.rarity/2;
                for(int i=0;i<count;i++){
                    float seed=c.species*.28f+i*2.39f, t=Repeat(anim*.42f+seed,1);
                    float xx=x+scale*(Cos(seed)*18+(left?1:-1)*t*8);
                    float yy=y-scale*(3+t*14+Sin(seed)*6);
                    Color32 halo=Tone(spec.rarity,anim,t,false);
                    halo.a=(byte)(Sin(t*PI)*opacity*208);
                    int u=RoundToInt(xx),v=RoundToInt(yy);
                    Dot(u,v,halo);
                    if(spec.rarity>=7&&t>.4f&&t<.62f){
                        Dot(u+1,v,halo);Dot(u-1,v,halo);Dot(u,v+1,halo);Dot(u,v-1,halo);
                    }
                }
            }
            Stamp(fish,spec.col,spec.row,x,y,scale,left,c.mutation,opacity,true);
            if(c.mutation>=0){
                for(int i=0;i<5;i++){
                    float a=anim*2+i*1.25f;
                    Dot((int)(x+Cos(a)*19*scale),(int)(y+Sin(a)*10*scale),dyes[c.mutation]);
                }
            }
        }
        void DrawPlayer(){
            float x=X-cam,y=168-top;
            int f=walking?4+(int)walk%6:(int)(anim*1.8f)%4;
            if(!walking&&f==3&&anim%2.25f<2.10f)f=0;
            if(phase==Phase.Charge)f=10+Min(2,(int)(phaseAge*7));
            if(phase==Phase.Flight)f=13+Min(2,(int)(phaseAge*9));
            if(phase==Phase.Rise||phase==Phase.Reel||phase==Phase.Return)f=16+(int)(phaseAge*6)%3;
            Line(x-8,y,x+8,y,RGB(0x261424,183));
            Line(x-5,y+1,x+5,y+1,RGB(0x392239,140));
            Stamp(hero,f,0,x,y-20,1,face<0);
            float px=x+(handX[f]-20)*face,py=y+handY[f]-40;
            float angle=phase==Phase.Charge?Lerp(.85f,2.25f,Clamp01(phaseAge*3)):phase==Phase.Flight?.4f:phase==Phase.Reel?1.03f:.83f;
            float rx=px+Cos(angle)*face*35,ry=py-Sin(angle)*35;
            var wood=RGB(0x422239);
            Line(px,py+1,rx,ry+1,wood);
            Line(px,py,rx,ry,p.rod==0?RGB(0xffcb74):dyes[(p.rod+2)%11]);
            Line(px-face*3,py+3,px+face*4,py-4,wood);
            if(phase==Phase.Walk||phase==Phase.Charge){
                Line(rx,ry,rx,ry+17,RGB(0xfff3ca,165));
                Line(rx,ry+17,rx,ry+19,RGB(0xe35442));
                Dot((int)rx,(int)ry+20,RGB(0xfffcef));
                return;
            }
            float xx=hx-cam,yy=hy-top;
            var stringColor=RGB(0xfff4db,194);
            if(wet)Line(xx-10,-1,xx,yy,stringColor);
            else Line(rx,ry,xx,yy,stringColor);
            for(int i=0;i<keep.Count;i++){
                int side=i%2==0?1:-1;
                float swing=p.options.quiet?0:Sin(anim*3+i)*1.5f;
                float offset=Min(16,Max(7,96f/Max(1,keep.Count)));
                DrawCatch(keep[i],xx+side*(14+swing),yy+7-(i/2)*offset,.57f,side==1,1);
            }
            if(wet&&p.options.contrast){
                for(int d=0;d<120;d++){
                    float theta=d*PI/60;
                    for(int j=14;j<=17;j++)
                        Dot(RoundToInt(xx+j*Cos(theta)),RoundToInt(yy+j*Sin(theta)),j==14||j==17?ink:gold);
                }
            }
            Stamp(icons,15,0,xx,yy,wet?1.1f:.67f);
            if(splash>0)for(int i=0;i<12;i++){
                float s=1-splash/.6f;
                Dot((int)((wet?waterX:returnX)-cam+(i-6)*s*8),(int)(Sea-top-Sin(s*PI)*(6+i%4*3)),RGB(0xc3faf6));
            }
        }
        Color water;
        void LateUpdate()
        {
            if(loaded!=p.world){
                loaded=p.world;
                foreach(string layer in layers)sea.SetTexture("_"+layer,Resources.Load<Texture2D>("Land/"+layer+loaded));
                ColorUtility.TryParseHtmlString("#"+oceans[loaded],out water);
            }
            Array.Clear(dots,0,dots.Length);
            if(wet){
                foreach(var s in school)
                    if(!s.taken&&SwimY(s)-top>Sea-top+4)
                        DrawCatch(s.loot,s.x,SwimY(s)-top,s.scale,s.pace<0,s.fade);
            }else{
                for(int i=0;i<32;i++){
                    int xx=(int)Repeat(i*57+anim*6-cam*.7f,480);
                    int yy=(int)(125+Sin(i*82+anim*.57f)*33+Cos(i*17-anim*1.3f)*6);
                    if(game.Event==1){yy=(int)Repeat(i*89+anim*52,183);Line(xx,yy,xx+4,yy-5,RGB(0xffecb2));}
                    else if(game.Event==2)Line(xx,yy,xx+1,yy+1,RGB(0xffacce));
                    else if(Sin(anim*1.5f+i)>.2f)Dot(xx,yy,RGB(0xffec8d,194));
                }
            }
            DrawPlayer();
            canvas.SetPixels32(dots);
            canvas.Apply(false);
            sea.SetVector("_View",new Vector4(Round(cam),top,Screen.width,Screen.height));
            sea.SetVector("_Cycle",new Vector4(p.clock,anim,wet?1:0,game.Event));
            sea.SetFloat("_Zone",p.world);
            sea.SetFloat("_Deluxe",p.options.experimental?1:0);
            sea.SetFloat("_Calm",p.options.quiet?1:0);
            sea.SetVector("_Hook",new Vector4(waterX-cam,returnX-cam,splash,wet?1:0));
            sea.SetVector("_Ocean",new Vector4(water.r,water.g,water.b,LightPass()?1:0));
        }
    }
}
