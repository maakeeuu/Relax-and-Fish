using System;
using System.Collections.Generic;
using System.IO;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using static UnityEngine.Mathf;
using Random=UnityEngine.Random;

namespace Relax
{
    enum Phase { Walk=0, Charge=1, Flight=2, Down=3, Rise=4, Reel=5, Return=6 }
    [Serializable]
    sealed class Swimmer
    {
        public Catch loot;
        public float x,y,pace,phase,scale,fade;
        public bool taken;
    }

    sealed partial class Jetty:MonoBehaviour
    {
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
        static void StartGame() => new GameObject("Ивовая пристань").AddComponent<Jetty>();

        Profile p=>game.p;
        Economy game;
        Journal journal;
        Stats pole;
        Phase phase;
        float age, anim, phaseAge, face=1, walk, cam, top, hx, hy, aim, depth, range, waterX, velocity;
        float load, reel, noticeTime, splash, afterSave, mouseIdle, returnX;
        int fishCount;
        bool fast, auto, walking;
        Vector3 lastMouse;
        string notice="";
        readonly List<Swimmer> school=new List<Swimmer>();
        readonly List<Catch> keep=new List<Catch>();
        readonly int[] docks={140,270,380,493,608,708};
        const float Sea=184;
        float X=>p.playerX;
        float CameraHome=>Max(0,X-235);
        float Needle=>.5f+.5f*Sin(phaseAge*2.85f-PI/2);
        bool Good=>Abs(Needle-.69f)<(p.options.assisted?.20f:.115f);
        bool wet=>phase==Phase.Down||phase==Phase.Rise;
        int Station{
            get {
                for(int i=0;i<docks.Length;i++)
                    if(Abs(X-docks[i])<41&&(i!=2||p.world>0))return i;
                return -1;
            }
        }
        void Awake()
        {
            var args=Environment.GetCommandLineArgs();
            check=Array.IndexOf(args,"-harbourTest")>=0;
            string folder=check?Path.Combine(Application.temporaryCachePath,"WillowQA",Guid.NewGuid().ToString("N")):Application.persistentDataPath;
            journal=new Journal(folder);
            game=new Economy(journal.Read(),check?745:Environment.TickCount);
            if(p.clock==0 && p.day==0 && p.casts==0)p.clock=80;
            p.options.Apply(!check);
            if(check){Application.runInBackground=true;Random.InitState(761);}
            cam=CameraHome;
            RestoreCast();
            InitView();
            InitAudio();
            if(journal.notice!="")Say(journal.notice);
            if(check)StartCoroutine(CheckPlayer());
        }
        void OnApplicationQuit(){Save();}
        void OnApplicationFocus(bool focus){if(!focus&&game!=null&&!check) Save();}
        bool Save(){
            afterSave=0;
            if(game==null)return false;
            p.pending=CaptureCast();
            if(journal.Write(p))return true;
            Say(journal.notice);
            return false;
        }
        void Say(string s){notice=s;noticeTime=3.6f;}
        void Change(Phase next){phase=next;phaseAge=0;}
        void Update()
        {
            float dt=Min(Time.unscaledDeltaTime,.075f);
            noticeTime-=dt;
            if(!p.options.quiet)anim+=dt;
            bool wasOpen=page!=Page.None;
            HandleMenu();
            if(wasOpen||page!=Page.None)return;
            age+=dt;
            afterSave+=dt;
            if(afterSave>30)Save();
            game.Tick(dt);
            phaseAge+=dt;
            splash=Max(0,splash-dt);
            float axis=(Input.GetKey(KeyCode.RightArrow)||Input.GetKey(KeyCode.D)?1:0)-(Input.GetKey(KeyCode.LeftArrow)||Input.GetKey(KeyCode.A)?1:0);
            bool tap=Input.GetKeyDown(KeyCode.Space);
            bool held=Input.GetKey(KeyCode.Space);
            if(check)TestControls(ref axis,ref tap,ref held);
            if(p.autoOwned && Input.GetKeyDown(KeyCode.F)){
                auto=!auto;
                Say(auto?"Автолов включён":"Автолов выключен");
            }
            switch(phase){
                case Phase.Walk:
                    if(axis!=0){auto=false;face=Sign(axis);}
                    walking=axis!=0;
                    p.playerX=Clamp(X+axis*91*dt,38,966);
                    if(walking){
                        float prev=walk;walk+=dt*10;
                        if((int)walk/3!=(int)prev/3)Sound(0);
                    }
                    cam=Lerp(cam,CameraHome,1-Exp(-9*dt));
                    if(Input.GetKeyDown(KeyCode.E)&&Station>=0){Open(stations[Station]);return;}
                    if(tap||auto&&phaseAge>.85f){
                        if(X<895){Say("Пройдите вправо, к краю причала.");auto=false;}
                        else {Change(Phase.Charge);face=1;walking=false;}
                    }
                    break;
                case Phase.Charge:
                    if(auto?phaseAge>.64f:!held)Launch();
                    break;
                case Phase.Flight:
                case Phase.Return:
                    bool back=phase==Phase.Return;
                    float t=Clamp01(phaseAge/(.76f+range*.004f));
                    float progress=SmoothStep(0,1,back?1-t:t);
                    hx=Lerp(X+31,back?returnX:waterX,progress);
                    hy=Lerp(138,Sea,progress)-74*Sin(progress*PI);
                    cam=Lerp(CameraHome,waterX-240,progress);
                    if(t>=1){
                        if(back)Finish();
                        else {
                            splash=.6f;Sound(2);Change(Phase.Down);aim=240;mouseIdle=2;lastMouse=Input.mousePosition;
                        }
                    }
                    break;
                case Phase.Down:
                case Phase.Rise:
                    Swim(dt,axis,tap);
                    break;
                case Phase.Reel:
                    float difficulty=(fishCount/(float)pole.slots+load/pole.kg)*.5f;
                    if(tap||auto||p.options.assisted&&held) {
                        float add=auto?dt*.42f:p.options.assisted&&held?dt*.56f:.157f;
                        reel+=add*(1.12f+pole.ease-.32f*difficulty);
                        if(tap)Sound(4);
                    }
                    reel=Clamp01(reel-dt*.043f);
                    if(reel>=.84f||phaseAge>=4.5f){
                        int lose=FloorToInt(fishCount*Lerp(.5f,0,Clamp01(reel/.84f))+.0001f);
                        for(int i=0;i<lose;i++){
                            int j;
                            do{j=Random.Range(0,keep.Count);}while(!keep[j].IsFish);
                            keep.RemoveAt(j);
                        }
                        Change(Phase.Return);Sound(2);
                    }
                    break;
            }
        }
        void Launch()
        {
            float force=Good?2:1;
            pole=game.BeginCast();
            depth=pole.depth*force;
            range=pole.range*force;
            waterX=X+range*18;
            velocity=52+Sqrt(depth)*7;
            keep.Clear();school.Clear();load=0;fishCount=0;fast=false;reel=0;
            int n=Clamp(RoundToInt(19+depth*.46f),24,52);
            for(int i=0;i<n+3;i++){
                float metres=(i<n?(i+Random.value)/n:Random.Range(.2f,.94f))*depth;
                var c=game.Spawn(metres,range,i>=n);
                if(c==null) continue;
                if(c.item==0&&p.dryCasts>=Book.TicketPity)metres=depth*.995f;
                school.Add(new Swimmer{
                    x=Random.Range(26,454),y=Sea+Max(21,metres*14),
                    phase=Random.value*6.28f,pace=Random.Range(10f,27f)*(Random.value>.5f?1:-1),
                    scale=c.IsFish?Clamp(.53f+.25f*Sqrt(c.kg),.6f,1.42f):.89f,loot=c
                });
            }
            Sound(1);Change(Phase.Flight);
            hx=X+31;hy=138;
        }
        float SwimY(Swimmer s)=>s.y+Sin(s.phase+age*1.35f)*3;
        void Swim(float dt,float axis,bool tap)
        {
            var mouse=Input.mousePosition;
            if((mouse-lastMouse).sqrMagnitude>1){mouseIdle=0;lastMouse=mouse;}
            mouseIdle+=dt;
            var target=auto||check?Best():null;
            if(target!=null)aim=target.x;
            else if(axis!=0){aim+=axis*dt*240;mouseIdle=3;}
            else if(mouseIdle<2)aim=(mouse.x-Screen.width*.5f)/Min(Screen.width/480f,Screen.height/270f)+240;
            aim=Clamp(aim,14,466);
            hx=MoveTowards(hx,cam+aim,dt*515);
            bool down=phase==Phase.Down;
            if(tap&&!auto){fast=true;if(down){Change(Phase.Rise);down=false;}}
            hy=Clamp(hy+velocity*dt*(down?1:fast?-1.28f:-.64f),Sea,Sea+depth*14);
            float follow=Max(0,hy-Sea);
            top=Round(follow+49*SmoothStep(0,1,follow/113));
            if(down && hy>=Sea+depth*14-.01f)Change(Phase.Rise);
            foreach(var s in school)
            {
                if(s.taken)continue;
                s.fade=Min(1,s.fade+dt*2);
                if(s.loot.IsFish){
                    s.x+=s.pace*dt;
                    if(s.x<19||s.x>461)s.pace=Abs(s.pace)*(s.x<19?1:-1);
                }
                if(down||fishCount>=pole.slots||keep.Count>=pole.slots+3)continue;
                float dx=s.x-(hx-cam),dy=SwimY(s)-hy;
                if(Abs(dx)>11*s.scale+6||Abs(dy)>7*s.scale+6)continue;
                if(s.loot.IsFish){
                    if(load+s.loot.kg>pole.kg+.001f)continue;
                    load+=s.loot.kg;fishCount++;
                }
                keep.Add(s.loot);s.taken=true;
                Highlight(s.loot);
                Sound(3);
                if(fishCount>=pole.slots||load+.05f>=pole.kg||keep.Count>=pole.slots+3)fast=true;
            }
            if(!down && hy<=Sea){
                top=0;returnX=hx;hy=Sea;splash=.45f;
                Change(fishCount>0?Phase.Reel:Phase.Return);
            }
        }
        Swimmer Best()
        {
            float score=float.MaxValue;
            Swimmer best=null;
            foreach(var s in school){
                if(s.taken||s.y>hy+7&&phase==Phase.Rise||s.loot.kg+load>pole.kg+.01f)continue;
                float d=Abs(s.y-hy)+Abs(s.x-hx+cam)*.11f;
                if(phase==Phase.Down)d=Sea+depth*14-s.y;
                if(d<score){score=d;best=s;}
            }
            return best;
        }
        void Finish()
        {
            string result=game.Land(keep);
            recent.Clear();
            recent.AddRange(keep);
            Change(Phase.Walk);
            Sound(5);ShowLanding(result);
            school.Clear();keep.Clear();Save();
        }
    }
}
