using System.Collections;
using System.IO;
using UnityEngine;

namespace Relax
{
    sealed partial class Jetty
    {
        bool check,qaStart;
        int qaCount;
        void TestControls(ref float axis,ref bool tap,ref bool held){
            axis=qaStart&&phase==Phase.Walk&&p.casts==0&&X<937?1:0;
            tap=qaStart&&phase==Phase.Walk&&p.casts==0&&X>=937 || phase==Phase.Reel&&Time.frameCount%5==0;
            held=phase==Phase.Charge&&phaseAge<.69f;
        }
        string qaPath;
        IEnumerator Snap(string key){
            yield return new WaitForEndOfFrame();
            var tex=ScreenCapture.CaptureScreenshotAsTexture();
            File.WriteAllBytes(Path.Combine(qaPath,key+".png"),tex.EncodeToPNG());
            Destroy(tex);
            Debug.Log("SNAP "+key);
        }
        IEnumerator CheckPlayer(){
            string where=System.Environment.GetEnvironmentVariable("RELAX_QA_OUTPUT");
            qaPath=string.IsNullOrEmpty(where)?Path.Combine(Directory.GetParent(Application.dataPath).FullName,"Screens"):where;
            Directory.CreateDirectory(qaPath);
            yield return new WaitForSecondsRealtime(.6f);
            yield return Snap("shore");
            p.options.experimental=true;
            yield return Snap("deluxe");
            p.bag[10]=1;p.bait=10;
            p.options.rays=CanTrace;
            Debug.Log("DXR supported "+CanTrace);
            qaStart=true;
            yield return new WaitUntil(()=>phase==Phase.Charge&&phaseAge>.32f);
            yield return Snap("cast");
            yield return new WaitUntil(()=>phase==Phase.Down&&top>160);
            yield return Snap("dive");
            if(rays){
                var test=new Texture2D(480,270,TextureFormat.RFloat,false,true);
                RenderTexture.active=rays;
                test.ReadPixels(new Rect(0,0,480,270),0,0);
                RenderTexture.active=null;
                int shade=0;int lit=0;
                foreach(var c in test.GetPixels()){if(c.r<.7f)shade++;if(c.r>.93f)lit++;}
                Debug.Log("DXR shade="+shade+" lit="+lit);
                Destroy(test);
            }
            yield return new WaitUntil(()=>phase==Phase.Rise);
            yield return Snap("rise");
            CheckCastSave();
            yield return new WaitUntil(()=>phase==Phase.Reel||phase==Phase.Return);
            yield return Snap("reel");
            if(phase==Phase.Reel)CheckCastSave();
            yield return new WaitUntil(()=>p.casts>0);
            yield return new WaitForSecondsRealtime(.32f);
            yield return Snap("caught");
            var rare=new Catch{species=Book.SpeciesId(0,20),mutation=6,normalKg=3.1f,kg=5.1f};
            recent.Add(rare);
            ShowLanding("");
            yield return Snap("notable");
            yield return new WaitForSecondsRealtime(.42f);
            yield return Snap("shimmer");
            p.fish.Add(rare);
            p.playerX=708;Open(Page.Market);
            yield return Snap("market");
            qaCount=p.fish.Count;
            var price=game.SaleTotal();var before=p.coins;
            yield return UseButton("Оставить");
            AssertState(rare.favorite,"protected");
            yield return UseButton("Снять отметку");
            AssertState(!rare.favorite,"released");
            yield return UseButton("Продать всё");
            yield return Snap("sold");
            var read=journal.Read();
            Debug.Log("FISH TEST "+(qaCount>0&&read.coins==before+price&&read.fish.Count==0?"PASS":"FAIL")+" count="+qaCount+" sale="+price+" read="+read.coins);
            Open(Page.Settings);yield return Snap("settings");
            yield return NewRoute();
            Application.Quit();
        }
    }
}
