using System;
using System.Collections.Generic;
using System.Text;
using UnityEngine;
using static UnityEngine.Mathf;
using static Relax.Book;
namespace Relax
{
    sealed partial class Jetty
    {
        readonly struct Pigment
        {
            public readonly Color32 body,glint,shadow,inkA,inkB;
            public Pigment(int a,int b,int c,int d,int e){
                body=RGB(a);glint=RGB(b);shadow=RGB(c);inkA=RGB(d);inkB=RGB(e);
            }
        }
        // The last two colours are inks on the cream half of the notebook.
        static readonly Pigment[] spectrum={
            new Pigment(0xc9d8d8,0xfff9df,0x83a6ae,0x2d4551,0x475562),
            new Pigment(0x9fe884,0xefffb1,0x70d781,0x255c25,0x336416),
            new Pigment(0x77c8ff,0xd1f9ff,0x438ffd,0x154778,0x075779),
            new Pigment(0xd0a6ff,0xf5dcff,0xbb6afa,0x633590,0x7b348a),
            new Pigment(0xff97af,0xffdec6,0xff426a,0x8c1f46,0x8d2940),
            new Pigment(0xffbd63,0xfff5aa,0xff921b,0x7c3e07,0x864407),
            new Pigment(0xffabe6,0xffe6f4,0xed64b0,0x91275c,0x792670),
            new Pigment(0x63ffe1,0xffffd4,0x21e6d9,0x005851,0x005e6a),
            new Pigment(0xffdb4d,0xffffd3,0xffb019,0x744800,0x814000),
            new Pigment(0xbdbaff,0xe9fbff,0x888aff,0x373d94,0x4f358c),
            new Pigment(0xdab689,0xffeed1,0xc4884a,0x663817,0x773f25),
            new Pigment(0x78edc4,0xf0fb8c,0x40bda3,0x145641,0x3d5d00),
            new Pigment(0xffe1ae,0xfffdf1,0xffaa74,0x853411,0x7c442a),
            new Pigment(0xe9baff,0x9bfeff,0xa59cff,0x572e8d,0x015164),
            new Pigment(0xffa4ea,0x7afff4,0xfe82f9,0x8b265b,0x304598)
        };
        static readonly Pigment[] alterations={
            new Pigment(0xffc143,0xfff4a8,0xe69923,0x7c4700,0x73380a),
            new Pigment(0xb2f447,0xf4ffb4,0x9bcb25,0x3e5700,0x356208),
            new Pigment(0xb9f9ff,0xffffff,0x6cc9eb,0x234d69,0x18546d),
            new Pigment(0x65ef94,0xcaffc9,0x22dd71,0x035627,0x005d46),
            new Pigment(0x80b7ff,0xd7feff,0x6692ff,0x234884,0x00577c),
            new Pigment(0xff8e89,0xffcca7,0xff4641,0x931f2f,0x982e21),
            new Pigment(0x71ffd1,0xd0acff,0x26e9cb,0x045133,0x442685),
            new Pigment(0xffb7e9,0xffeca3,0xce7aff,0x882966,0x2b4091),
            new Pigment(0xc5acff,0xffb9ea,0x9056fa,0x562b89,0x822565),
            new Pigment(0xada7ed,0xe3c7ff,0x7560ed,0x452a6b,0x332980),
            new Pigment(0xffffbf,0xa3eeff,0xffda73,0x654311,0x214b83)
        };
        static float Shimmer(int type,float u,float t){
            float a=t*1.72f+type*.87f;
            float Wash(float pos)=>.5f+.5f*Sin(pos);
            float Sweep(float freq,float speed,float width)=>Pow(Max(0,Cos(u*freq-a*speed)),width);
            switch(type){
                case 0:return .15f+.22f*Wash(a*.5f);
                case 1:return Wash(a+u*5f)*.65f;
                case 2:return Sweep(5,1.3f,4)*.79f;
                case 3:return .3f*Wash(9*u+a)+.56f*Wash(6*u-a*1.1f);
                case 4:return Sweep(11,.8f,9)+.2f*Wash(a*3);
                case 5:return .22f+.78f*Sweep(5,1,7);
                case 6:return .3f+.7f*Wash(12*u+Sin(a)-a);
                case 7:return Max(Sweep(5,1.3f,6),Sweep(5,-1.3f,6));
                case 8:return Wash(12*Abs(u-.5f)-a*2);
                case 9:return Wash(u*4+a*.93f)*.9f;
                case 10:return Floor(Wash(12*u+Floor(a*2)*.48f)*4)/4;
                case 11:return Wash(Sin(10*u+a)*2-a*.84f);
                case 12:return .24f+.76f*Sweep(8,-.98f,3);
                case 13:return .5f+.35f*Sin(a*1.6f+u*6)+.15f*Sin(a+u*13);
                case 14:return Wash(a+u*6+Sin(u*7-a*.84f)*2);
                case 15:return Sweep(5,1.6f,11);
                case 16:return Wash(a*2+u*17+Sin(u*23));
                case 17:return Max(Sweep(9,1,12),Sweep(10,1.07f,12));
                case 18:return Repeat(u*3-Floor(a*5)*.1f,1);
                case 19:return Max(Sweep(8,-1,18),Sweep(9,1.3f,11));
                case 20:return Pow(Wash(2*a-u*3),3);
                case 21:return Wash(7*u+Sin(a*.8f)*4);
                case 22:return Wash(a+u*13);
                case 23:return Wash(a+Sin(u*20+a*.6f));
                case 24:return 1-Sweep(5,.77f,3);
                default:return .38f+.62f*Wash(9*u-a);
            }
        }
        readonly StringBuilder glyphs=new StringBuilder(800);
        const string Digits="0123456789ABCDEF";
        void BytePair(byte v){glyphs.Append(Digits[v>>4]).Append(Digits[v&15]);}
        static Color32 Tone(int type,float t,float u,bool light){
            var dye=type<15?spectrum[type]:alterations[type-15];
            float v=Shimmer(type,u,t);
            if(light)return Color32.Lerp(dye.inkA,dye.inkB,v);
            var col=Color32.Lerp(dye.body,dye.glint,v);
            if(type==14||type==22){
                var spectral=(Color32)Color.HSVToRGB(Repeat(.5f+u*.72f-t*.16f,1),.43f,1);
                col=Color32.Lerp(col,spectral,.8f);
            }
            return col;
        }
        void Jewel(float x,float y,float w,float h,string s,int size,int type,bool light=false,bool title=false,bool aura=false,bool mid=false){
            if(string.IsNullOrEmpty(s))return;
            if(type<0){Label(x,y,w,h,s,size,light?ink:shell,title,mid);return;}
            var dye=type<15?spectrum[type]:alterations[type-15];
            float t=p.options.quiet?0:Floor(anim*20)*.05f;
            var bounds=Box(x,y,w,h);
            style.font=title?titleFont:bodyFont;
            style.alignment=mid?TextAnchor.MiddleCenter:TextAnchor.MiddleLeft;
            style.wordWrap=false;
            style.fontSize=RoundToInt(size*unit*(p.options.large&&!title?1.12f:1));
            var content=new GUIContent(s);
            while(style.fontSize>10*unit&&style.CalcSize(content).x>bounds.width)style.fontSize--;
            if(aura && !light){
                Color32 fog=dye.shadow;
                fog.a=(byte)(type<2?12:26+10*Sin(t*2));
                style.normal.textColor=fog;
                for(int i=0;i<5;i++){
                    var soft=bounds;
                    soft.x+=Round(Cos(i*1.257f+t)*unit*2);
                    soft.y+=Round(Sin(i*1.257f+t)*unit*1.5f);
                    GUI.Label(soft,content,style);
                }
                if(type>=3){
                    float span=Min(w,style.CalcSize(content).x/unit);
                    for(int i=0;i<Min(6,1+type/3);i++){
                        float f=Repeat(.317f*i+t*(.16f+.02f*(type%5)),1);
                        float px=x+(mid?(w-span)/2:0)+Repeat(i*.453f+.87f+f*.23f,1)*span;
                        float py=y+h*(1-f);
                        Color32 point=dye.glint;
                        point.a=(byte)(Sin(f*PI)*130);
                        Bar(px,py,1.5f,1.5f,point);
                    }
                }
            }
            glyphs.Clear();
            for(int i=0;i<s.Length;i++){
                if(s[i]==' '){glyphs.Append(' ');continue;}
                Color32 c=((Color)Tone(type,t,(i+.5f)/s.Length,light)).gamma;
                glyphs.Append("<color=#");BytePair(c.r);BytePair(c.g);BytePair(c.b);
                glyphs.Append('>').Append(s[i]).Append("</color>");
            }
            style.richText=true;
            style.normal.textColor=Color.white;
            content.text=glyphs.ToString();
            GUI.Label(bounds,content,style);
            style.richText=false;
        }
        void QualityLines(float x,float y,float w,int tier,int mutation=-1,int size=18,bool price=false){
            Jewel(x,y,w,24,Rarities[tier],size,tier,false,false,true);
            if(mutation>=0){
                string text=Mutations[mutation]+(price?"   ×"+Multiplier[mutation].ToString("0.##"):"");
                Jewel(x,y+24,w,23,text,size-1,15+mutation,false,false,true);
            }
        }
        int QualityOf(Catch c)=>c.IsFish?Fish[c.species].rarity:Items[c.item].rarity;
        int Importance(Catch c)=>QualityOf(c)*32+(c.mutation>=0?16+c.mutation:0)+(c.IsFish?5:0);
        string CatchName(Catch c)=>c.IsFish?Fish[c.species].name:Items[c.item].name;
        readonly Dictionary<int,Texture2D> portraits=new Dictionary<int,Texture2D>();
        void FishPortrait(Catch c,float x,float y,float w,float h){
            if(!c.IsFish){Icon(Items[c.item].icon,x+(w-h)*.5f,y,h);return;}
            var s=Fish[c.species];
            if(c.mutation<0){Pic(fish,s.col,s.row,x,y,w,h);return;}
            int code=c.species*16+c.mutation;
            if(!portraits.TryGetValue(code,out var painting)){
                if(portraits.Count>=64){
                    foreach(var previous in portraits.Values)Destroy(previous);
                    portraits.Clear();
                }
                painting=new Texture2D(48,32,TextureFormat.RGBA32,false){filterMode=FilterMode.Point};
                var paint=fish.t.GetPixels(s.col*48,fish.rows-(1+s.row)*32,48,32);
                for(int i=0;i<paint.Length;i++)paint[i]=Dye(paint[i],c.mutation,i%48,i/48,0);
                painting.SetPixels(paint);painting.Apply(false,true);portraits.Add(code,painting);
            }
            GUI.DrawTexture(Box(x,y,w,h),painting);
        }
    }
}
