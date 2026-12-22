using UnityEngine;
using static UnityEngine.Mathf;
namespace Relax
{
    sealed partial class Jetty
    {
        AudioSource sounds,surf;
        AudioClip[] clips;
        void InitAudio(){
            gameObject.AddComponent<AudioListener>();
            sounds=gameObject.AddComponent<AudioSource>();surf=gameObject.AddComponent<AudioSource>();
            clips=new AudioClip[7];
            var random=new System.Random(7371);
            for(int n=0;n<8;n++){
                int length=new[]{4700,13400,24900,11400,5500,19600,3900,441000}[n];
                float[] samples=new float[length];
                float lp=0,slow=0;
                for(int i=0;i<length;i++){
                    float f=i/(float)length,t=i/44100f;
                    float a=(float)random.NextDouble()*2-1;
                    lp=Lerp(lp,a,.18f);slow=Lerp(slow,a,.014f);
                    float v;
                    switch(n){
                        case 0:v=(lp+Sin(t*770)*.33f)*Exp(-6*f);break;
                        case 1:v=(lp-slow)*Sin(f*PI)*.5f;break;
                        case 2:v=lp*.76f+slow*2+Sin(t*(3400+1200*f))*.05f;break;
                        case 3:v=.27f*Sin(t*(1560+f*3300));break;
                        case 4:v=lp*Cos(t*1900)+Sin(t*2004)*.1f;break;
                        case 5:v=Sin(t*(2030+f*3840))*.13f+lp*.22f;break;
                        case 6:v=Sin(t*1491)*.18f+lp*.35f;break;
                        default:v=(slow*1.1f+lp*.18f)*(.18f+.13f*Sin(t*2.514f)+.05f*Cos(t*4.4f));break;
                    }
                    samples[i]=v*Min(1,i/140f)*Min(1,(length-i)/550f)*(n<7?Exp(-2.2f*f):1);
                }
                var clip=AudioClip.Create("Берег "+n,length,1,44100,false);clip.SetData(samples,0);
                if(n<7)clips[n]=clip;
                else {surf.clip=clip;surf.loop=true;surf.Play();}
            }
        }
        void Sound(int id){
            if(!sounds)return;
            sounds.pitch=.96f+Repeat(age*5,.09f);sounds.PlayOneShot(clips[id],.68f);
        }
    }
}