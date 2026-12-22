using System;
using System.Collections.Generic;
using UnityEngine;

namespace Relax
{
    [Serializable]
    internal struct CastSnapshot
    {
        public Phase phase;
        public Stats pole;
        public float age, anim, phaseAge, cam, top, hx, hy, aim, depth, range, waterX, velocity;
        public float load, reel, splash, returnX;
        public int fishCount;
        public bool fast, auto;
        public List<Swimmer> school;
        public List<Catch> keep;

        static bool ValidLoot(Catch c)
        {
            if(c==null)return false;
            if(!c.IsFish)return c.item>=0 && c.item<Book.Items.Length;
            return c.species<Book.Fish.Length && c.kg>0 &&
                c.mutation>=-1 && c.mutation<Book.Mutations.Length &&
                c.origin>=0 && c.origin<Book.Worlds.Length;
        }

        public bool Valid()
        {
            if(phase==Phase.Walk)return true;
            if(phase<Phase.Flight || phase>Phase.Return || school==null || keep==null ||
                pole.slots<=0 || !(pole.kg>0 && velocity>0 && depth>0 && range>0) ||
                fishCount<0 || fishCount>pole.slots || keep.Count>pole.slots+3)return false;
            foreach(var s in school)
                if(s==null || !ValidLoot(s.loot))return false;
            foreach(var c in keep)
                if(!ValidLoot(c))return false;
            return true;
        }
    }

    sealed partial class Jetty
    {
        CastSnapshot CaptureCast()
        {
            if(phase==Phase.Walk || phase==Phase.Charge)return default;
            return new CastSnapshot{
                phase=phase,pole=pole,age=age,anim=anim,phaseAge=phaseAge,
                cam=cam,top=top,hx=hx,hy=hy,aim=aim,depth=depth,range=range,
                waterX=waterX,velocity=velocity,load=load,reel=reel,splash=splash,
                returnX=returnX,fishCount=fishCount,fast=fast,auto=auto,
                school=school,keep=keep
            };
        }

        void RestoreCast()
        {
            var s=p.pending;
            if(s.phase==Phase.Walk)return;
            phase=s.phase;pole=s.pole;age=s.age;anim=s.anim;phaseAge=s.phaseAge;
            cam=s.cam;top=s.top;hx=s.hx;hy=s.hy;aim=s.aim;
            depth=s.depth;range=s.range;waterX=s.waterX;velocity=s.velocity;
            load=s.load;reel=s.reel;splash=s.splash;returnX=s.returnX;
            fishCount=s.fishCount;fast=s.fast;auto=s.auto&&p.autoOwned;
            school.Clear();school.AddRange(s.school);
            keep.Clear();keep.AddRange(s.keep);
            lastMouse=Input.mousePosition;mouseIdle=2;
            game.ResumeCast(pole);
            p.pending=default;
        }

        void CheckCastSave()
        {
            if(!check)return;
            var before=JsonUtility.ToJson(CaptureCast());
            int count=p.casts, bait=p.bait;
            int[] bag=(int[])p.bag.Clone();
            if(!Save()){Debug.LogError("CAST SAVE FAIL: write");return;}
            var loaded=journal.Read();
            if(loaded.pending.phase==Phase.Walk){Debug.LogError("CAST SAVE FAIL: missing cast");return;}
            game=new Economy(loaded,745);
            phase=Phase.Walk;cam=top=hx=hy=0;
            RestoreCast();
            bool ok=before==JsonUtility.ToJson(CaptureCast()) && p.casts==count && p.bait==bait &&
                    p.bag.Length==bag.Length;
            for(int i=0;ok && i<bag.Length;i++)ok=p.bag[i]==bag[i];
            string detail=$" phase={phase} cam={cam} top={top} school={school.Count} keep={keep.Count}";
            if(ok)Debug.Log("CAST SAVE PASS"+detail);
            else Debug.LogError("CAST SAVE FAIL"+detail);
        }
    }
}
