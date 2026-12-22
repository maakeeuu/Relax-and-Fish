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
            qaPath=Path.Combine(Directory.GetParent(Application.dataPath).FullName,"Screens");
            Directory.CreateDirectory(qaPath);
            yield return new WaitForSecondsRealtime(.6f);
            yield return Snap("shore");
            qaStart=true;
            yield return new WaitUntil(()=>phase==Phase.Charge&&phaseAge>.32f);
            yield return Snap("cast");
            yield return new WaitUntil(()=>phase==Phase.Down&&top>160);
            yield return Snap("dive");
            yield return new WaitUntil(()=>phase==Phase.Rise);
            yield return Snap("rise");
            yield return new WaitUntil(()=>phase==Phase.Reel||phase==Phase.Return);
            yield return Snap("reel");
            yield return new WaitUntil(()=>p.casts>0);
            yield return Snap("caught");
            p.playerX=708;Open(Page.Market);
            yield return Snap("market");
            qaCount=p.fish.Count;
            var price=game.SaleTotal();var before=p.coins;
            var sell=buttons.Find(b=>b.text.StartsWith("Продать всё"));
            sell.click?.Invoke();
            yield return Snap("sold");
            var read=journal.Read();
            Debug.Log("FISH TEST "+(qaCount>0&&read.coins==before+price&&read.fish.Count==0?"PASS":"FAIL")+" count="+qaCount+" sale="+price+" read="+read.coins);
            Open(Page.Settings);yield return Snap("settings");
            Application.Quit();
        }
    }
}