using System.Collections;
using System.Collections.Generic;
using System.IO;
using UnityEngine;
using static Relax.Book;
namespace Relax
{
    sealed partial class Jetty
    {
        readonly List<string> clicks=new List<string>();
        int faults;
        void AssertState(bool value,string label){
            if(!value){faults++;Debug.LogError("QA FAIL "+label);}
            else clicks.Add("OK   "+label);
        }
        IEnumerator UseButton(string prefix){
            yield return new WaitForEndOfFrame();
            int idx=buttons.FindIndex(b=>b.text.StartsWith(prefix,System.StringComparison.Ordinal));
            if(idx<0){AssertState(false,page+" missing "+prefix);yield break;}
            var item=buttons[idx];
            var pt=item.r.center;
            int match=buttons.FindIndex(b=>b.r.Contains(pt));
            AssertState(match==idx,"hit "+page+" / "+item.text);
            if(match==idx)item.click.Invoke();
            yield return null;
        }
        IEnumerator NewRoute(){
            bool rt=CanTrace;
            if(rt)yield return UseButton("RTX");
            yield return UseButton("Экспериментальная");
            AssertState(!p.options.experimental&&!p.options.rays,"lighting disabled");
            yield return UseButton("Экспериментальная");
            if(rt)yield return UseButton("RTX");
            yield return UseButton("Меньше движения");
            float start=anim;
            yield return null;
            AssertState(start==anim,"animation paused");
            yield return UseButton("Меньше движения");
            yield return UseButton("Контраст");
            yield return UseButton("Помощь при");
            yield return UseButton("Крупный");
            yield return UseButton("Звук");
            yield return UseButton("Подсказки");
            yield return UseButton("Лимит");
            var read=journal.Read();
            AssertState(read.options.experimental&&read.options.rays==rt&&read.options.contrast&&read.options.assisted&&read.options.large&&!read.options.guide&&read.options.volume==5&&read.options.fps==3,"saved settings");
            yield return Snap("large");
            if(System.Array.IndexOf(System.Environment.GetCommandLineArgs(),"-qaDisplay")>=0){
                yield return UseButton("Разрешение");
                yield return new WaitForSecondsRealtime(.42f);
                AssertState(Screen.width==Options.Width[p.options.size],"window "+Screen.width+"x"+Screen.height);
                yield return UseButton("Полный экран");
                yield return new WaitForSecondsRealtime(.65f);
                AssertState(Screen.fullScreen,"borderless");
                p.options.size=1;
                yield return UseButton("Полный экран");
                yield return new WaitForSecondsRealtime(.6f);
                AssertState(!Screen.fullScreen,"windowed");
            }
            yield return UseButton("Подсказки");
            yield return UseButton("Сумка");
            p.bag[5]=1;
            yield return UseButton(Items[5].name);
            yield return UseButton("Выпить");
            AssertState(p.bag[5]==0&&p.timers[5]>0,"potion");
            yield return UseButton("Садок");
            AssertState(sheetPage==1,"creel");
            yield return UseButton("В сумку");
            yield return UseButton("Снасти");
            yield return Snap("gear");
            yield return UseButton("Атлас рыб");
            yield return UseButton("Следующий мир");
            yield return UseButton("Предыдущий мир");
            yield return UseButton("Далее");
            yield return UseButton("Назад");
            AssertState(atlasWorld==0&&first==0,"atlas navigation");
            yield return UseButton("Награды");
            yield return UseButton("Подсказки");
            yield return UseButton("Под водой");
            AssertState(page==Page.Guide&&selected==2,"guide");
            yield return UseButton("Настройки");
            yield return UseButton("Продолжить");
            AssertState(page==Page.None,"back to shore");
            p.coins=2500000;
            p.options.large=false;
            p.options.fps=2;
            p.options.Apply(false);
            Open(Page.Bait);
            yield return UseButton("Купить 3");
            yield return UseButton("Насадить");
            AssertState(p.bait==10&&p.bag[10]==3,"three bait");
            yield return UseButton("Снять");
            Open(Page.Rods);
            yield return UseButton(Rods[1].name);
            yield return UseButton("Купить за");
            for(int j=0;j<3;j++)yield return UseButton(Upgrades[j]+" +");
            AssertState(p.rod==1&&p.rods[1].upgrades[2]==1,"rod and upgrades");
            Open(Page.Market);
            yield return UseButton("Купить товары");
            yield return UseButton("Купить за");
            var specimen=game.Stock(0);
            yield return UseButton(Fish[specimen.species].name);
            yield return UseButton("Купить за");
            yield return UseButton("К продаже");
            AssertState(p.fish.Count==1&&p.bag[1]>0,"wares");
            yield return UseButton("Продать за");
            AssertState(p.fish.Count==0&&focus<0,"single sale focus");
            for(int i=0;i<15;i++){
                var c=new Catch{species=SpeciesId(0,RarityStart[i]),origin=0,kg=1.2f,normalKg=1.2f,mutation=i<11?i:-1};
                p.fish.Add(c);p.album[c.species]=1;p.record[c.species]=c.kg;
                AssertState(QualityOf(c)==i,"tier "+i);
            }
            Open(Page.Mutation); Select(3);
            p.bag[2]=1;
            yield return UseButton("Свиток ");
            int prev=p.fish[selected].mutation;
            yield return UseButton("Великий");
            AssertState(p.fish[selected].mutation!=prev&&p.bag[2]==0,"greater mutation");
            yield return Snap("mutation");
            Open(Page.Diary);Select(20);p.album[20]=1;p.record[20]=5.1f;p.recordDye[20]=7;
            yield return Snap("atlas");
            Open(Page.Market);Select(13);
            yield return Snap("myth");
            Open(Page.None);p.playerX=779;cam=CameraHome;
            p.clock=907;
            yield return Snap("moon");
            p.clock=968;
            yield return Snap("night");
            p.bag[0]=Worlds.Length-1;
            for(int w=1;w<Worlds.Length;w++){
                Open(Page.Travel);Select(w);
                if(w==1)yield return Snap("travel");
                yield return UseButton("Переехать");
                AssertState(p.world==w&&p.unlocked==w&&p.bag[0]==Worlds.Length-1-w,"world "+(w+1));
                p.clock=95;noticeTime=0;
                yield return null;
                yield return Snap("world"+(w+1));
                if(w==1){
                    Open(Page.Enchant);p.bag[4]=1;
                    yield return UseButton("Улучшенный");
                    AssertState(p.rods[p.rod].first>=0&&p.rods[p.rod].second>=0,"double enchantment");
                    if(!game.Stats().locked){p.bag[3]=1;yield return UseButton("Камень");}
                    yield return Snap("enchant");
                }
                if(w==ReelWorld){
                    Open(Page.Rods);
                    yield return UseButton("Автолов");
                    AssertState(p.autoOwned,"autofishing");
                }
            }
            p.playerX=938;cam=CameraHome;auto=true;
            int castsBefore=p.casts;float startAge=age;
            yield return new WaitUntil(()=>p.casts>castsBefore||age-startAge>35);
            auto=false;
            AssertState(p.casts==castsBefore+1,"automatic cast in final world");
            Open(Page.Travel);yield return UseButton("Новый круг");
            yield return UseButton("Остаться");
            AssertState(p.world==9&&p.rebirths==0,"cancel rebirth");
            yield return UseButton("Новый круг");
            yield return UseButton("Начать новый круг");
            AssertState(p.world==0&&p.rod==Heirloom&&p.rods[Heirloom].second>=0&&p.rebirths==1,"rebirth");
            Save();Save();
            string folder=Path.Combine(qaPath,"journal");
            var probe=new Journal(folder);probe.Write(p);probe.Write(p);
            File.WriteAllText(Path.Combine(folder,"harbour.json"),"{\"version\":2,\"data\":\"damaged\"}");
            AssertState(probe.Read().rebirths==1&&probe.notice.Length>0,"restore backup");
            Open(Page.Settings);
            yield return new WaitForEndOfFrame();
            var quit=buttons.Find(b=>b.text=="Сохранить и выйти");
            AssertState(quit.click!=null,"save and exit");
            File.WriteAllLines(Path.Combine(qaPath,"checks.txt"),clicks);
            Debug.Log("UI ROUTE "+(faults==0?"PASS":"FAIL")+" checks="+clicks.Count+" failures="+faults);
            quit.click?.Invoke();
        }
    }
}
