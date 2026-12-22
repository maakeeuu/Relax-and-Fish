using System;
using UnityEngine;
using static UnityEngine.Mathf;
using static Relax.Book;
namespace Relax
{
    sealed partial class Jetty
    {
        static readonly Page[] tabs={Page.Bag,Page.Gear,Page.Diary,Page.Goals,Page.Guide,Page.Settings};
        static readonly string[] guide={"На причале","Заброс","Под водой","Вытягивание","Лавки","Миры","События","Чары","Мутации","Доступность"};
        static readonly string[] lessons={
            "A и D или стрелки для ходьбы. Лавки слева. Забрасывайте с правого края пирса.",
            "Зажмите пробел. Отпустите на зелёном, чтобы удвоить дальность и глубину.",
            "Ведите крючок мышью или A и D. Рыба и предметы цепляются только на подъёме. Пробел ускорит возвращение.",
            "Нажимайте пробел до зелёной отметки. Даже без нажатий останется хотя бы половина рыб.",
            "У торговца нажмите E. Рыбу с ракушкой он оставит вам. Садок открывается клавишей C, сумка клавишей I.",
            "Для переезда нужны монеты и билет из воды. Касса слева. В четвёртом мире продают катушку для автолова (F).",
            "У каждого события своя рыба и призовая удочка. День длится 12 минут, ночь 8 минут.",
            "Со второго мира у стола чар можно потратить камень. Обычный меняет первые чары. Улучшенный добавит недостающие или заменит оба зачарования.",
            "У аквариума выберите рыбу и свиток. Мутация меняет окрас, массу и цену. Великий свиток срабатывает всегда.",
            "Esc откроет настройки. Для выбора используйте Tab и Shift+Tab. Enter подтвердит действие. В режиме помощи пробел можно удерживать."
        };
        bool exitAnyway;
        void BookView(){
            Bar(-1000,-1000,2960,2540,RGB(0x040f1b,136));
            GUI.DrawTexture(Box(48,42,864,444),bookArt);
            Label(84,52,280,45,page==Page.Bag&&sheetPage==1?"Садок":titles[(int)page],28,shell,true);
            GUI.DrawTexture(Box(418,51,144,48),trim);
            Icon(0,632,61,28);Label(671,52,109,45,p.coins.ToString(),20,gold);
            Button(795,57,84,35,"Esc",()=>{Save();Open(Page.None);});
            if(page==Page.Settings)Settings();
            else if(page==Page.Reborn)Reborn();
            else Body();
            for(int i=0;i<tabs.Length;i++){
                var a=tabs[i];
                Button(77+i*135,431,129,38,titles[(int)a],()=>Open(a),page==a,-1,i);
            }
        }
        void Heading(string s)=>Label(427,114,437,41,s,25,gold,true);
        void Note(string s,int y=158,int height=80)=>Label(428,y,430,height,s,17,shell,false,false,true);
        void Do(int i,string s,Action action,bool key=false,int icon=-1){
            Button(427+i%2*222,316+i/2*43,214,36,s,action,key,icon);
        }
        void RowsView(int count,Func<int,string> name,Func<int,int> ico=null,Func<int,int> tier=null,Func<int,Catch> sample=null){
            selected=Clamp(selected,0,Max(0,count-1));first=selected/Rows*Rows;
            if(count==0){
                Icon(15,190,192,60);
                Label(82,256,280,42,"Садок пуст",20,ink,true,true);return;
            }
            for(int j=first;j<Min(count,first+Rows);j++){
                int k=j;
                float y=118+(j-first)*39;
                string value=name(j);
                var c=sample?.Invoke(j);
                int ix=ico?.Invoke(k)??-1;
                int rank=tier?.Invoke(k)??-1;
                int id=Hit(78,y,289,38,value,()=>Select(k));
                bool chosen=selected==k;
                if(chosen||Pointed(id))Frame(78,y,289,38,chosen?pressed:ivory,9);
                else Bar(87,y+37,270,1,RGB(0xd0a76c,132));
                int start=91;
                if(c!=null){FishPortrait(c,84,y+4,45,30);start=135;}
                else if(ix>=0){Icon(ix,87,y+6,25);start=117;}
                int extent=354-start;
                if(c!=null&&c.mutation>=0){
                    Jewel(start,y+2,extent,18,value,15,rank,true);
                    Jewel(start,y+19,extent,16,Mutations[c.mutation],13,15+c.mutation,true);
                }else if(rank>=0)Jewel(start,y+1,extent,36,value,16,rank,true);
                else Label(start,y+1,extent,36,value,16,ink);
                if(focus==id)Bar(83,y+10,3,18,rust);
            }
            if(count>Rows){
                Button(78,360,87,35,"Назад",first>0?()=>Select(first-Rows):(Action)null);
                Label(165,360,113,35,$"{first/Rows+1} / {(count+Rows-1)/Rows}",16,ink,false,true);
                Button(280,360,87,35,"Далее",first+Rows<count?()=>Select(first+Rows):(Action)null);
                if(Input.mouseScrollDelta.y!=0&&Box(72,113,308,286).Contains(Mouse)){
                    int step=Input.mouseScrollDelta.y>0?-Rows:Rows;
                    Select(Clamp(first+step,0,count-1));focus=-1;
                }
            }
        }
        void Body(){
            switch(page){
                case Page.Guide:
                    RowsView(guide.Length,i=>guide[i]);Heading(guide[selected]);
                    Note(lessons[selected],167,136);
                    Icon(18,421,334,36);Label(465,333,390,40,"Автосохранение включено",16,seafoam);break;
                case Page.Bag:case Page.Bait:if(sheetPage==1)CatchView();else ItemsView();break;
                case Page.Market:case Page.Mutation:CatchView();break;
                case Page.Wares:MarketView();break;
                case Page.Gear:case Page.Rods:case Page.Enchant:RodView();break;
                case Page.Diary:Atlas();break;
                case Page.Goals:
                    RowsView(Goals.Length,i=>Goals[i].name,i=>p.achieved[i]?25:-1);
                    var g=Goals[selected];
                    Heading(g.name);Note(g.description,155,55);
                    Icon(Items[g.reward].icon,425,214,70);
                    Label(510,215,334,30,p.achieved[selected]?"Получено":"Награда",16,seafoam);
                    Jewel(510,245,342,36,Items[g.reward].name,21,Items[g.reward].rarity,false,true,true);
                    Note($"Уровень {p.level}     {p.xp} / {game.XpNeed} XP     Рыб поймано   {p.caught}",342,45);break;
                case Page.Travel:Destinations();break;
            }
        }
        void Destinations(){
            RowsView(Worlds.Length,i=>(i+1)+".   "+Worlds[i],i=>i==p.world?26:-1);
            Heading(Worlds[selected]);
            if(previewWorld!=selected){
                previewWorld=selected;
                for(int i=0;i<3;i++)scenery[i]=Resources.Load<Texture2D>("Land/"+layers[i]+selected);
            }
            Frame(425,160,218,122,brass,10);
            Rect r=Box(433,168,202,106);
            GUI.DrawTextureWithTexCoords(r,scenery[0],new Rect(.14f,86/270f,.74f,184/270f));
            GUI.DrawTextureWithTexCoords(r,scenery[1],new Rect(.14f,86/270f,.38f,184/270f));
            GUI.DrawTextureWithTexCoords(r,scenery[2],new Rect(.49f,86/270f,.30f,184/270f));
            Icon(2,657,170,41);
            Label(704,164,154,50,selected<=p.unlocked?"Открыт":"Билеты   "+p.bag[0],17,seafoam);
            Icon(0,659,219,36);
            Label(704,217,154,40,selected<=p.unlocked?"Бесплатно":Fares[selected].ToString(),19,gold);
            Label(427,283,426,28,$"Круг   {p.rebirths+1}      Миры   {p.unlocked+1} / {Worlds.Length}",16,paper);
            Do(0,selected==p.world?"Вы здесь":selected>p.unlocked+1?"Сначала мир "+selected:selected<=p.unlocked?"Вернуться":"Переехать",selected==p.world||selected>p.unlocked+1?null:()=>{
                string msg=game.Travel(selected);
                if(p.world==selected){auto=false;Open(Page.None);}
                Act(msg);
            },true,2);
            if(p.unlocked==Worlds.Length-1)Do(1,"Новый круг",()=>Open(Page.Reborn));
        }
        int previewWorld=-1;
        readonly Texture2D[] scenery=new Texture2D[3];
        void Atlas(){
            int Id(int col)=>SpeciesId(atlasWorld,col);
            RowsView(34,i=>p.album[Id(i)]>0?Fish[Id(i)].name:i>=31?Events[i-31]:"Запись  "+(i+1),null,
                i=>Fish[Id(i)].rarity,i=>p.album[Id(i)]>0?new Catch{species=Id(i)}:null);
            int k=Id(selected);
            var sp=Fish[k];bool seen=p.album[k]>0;
            Jewel(426,115,432,40,seen?sp.name:"Запись "+(selected+1),25,sp.rarity,false,true,true);
            int recordDye=seen&&p.recordDye[k]<=Mutations.Length?p.recordDye[k]-1:-1;
            if(seen)FishPortrait(new Catch{species=k,mutation=recordDye},423,155,168,112);
            else Icon(18,466,171,74);
            QualityLines(602,155,245,sp.rarity,recordDye);
            Label(602,207,246,51,seen?$"Поймано   {p.album[k]}\nРекорд   {p.record[k]:0.#} кг":$"{sp.min:0.#} – {sp.max:0.#} кг"+(selected>=31?"\n"+Events[selected-31]:""),17,paper,false,false,true);
            Note(seen?sp.description:"Поймайте рыбу для записи в атласе.",262,46);
            Label(427,312,435,35,Worlds[atlasWorld],18,gold,true,true);
            Do(2,"Предыдущий мир",()=>{atlasWorld=(atlasWorld+Worlds.Length-1)%Worlds.Length;Select(0);});
            Do(3,"Следующий мир",()=>{atlasWorld=(atlasWorld+1)%Worlds.Length;Select(0);});
        }
        void ItemsView(){
            bool buy=page==Page.Bait;
            int start=buy?10:0;
            RowsView(buy?BaitItems.Length:Items.Length,i=>Items[start+i].name+"   ×"+p.bag[start+i]+(p.bait==start+i?"   •":""),i=>Items[start+i].icon,i=>Items[start+i].rarity);
            int k=start+selected;
            var a=Items[k];
            Jewel(427,114,432,40,a.name,25,a.rarity,false,true,true);
            Icon(a.icon,421,157,92);
            QualityLines(527,162,315,a.rarity);
            Label(527,189,328,66,a.description,17,shell,false,false,true);
            Note((a.minutes>0?$"{a.minutes} мин":"")+(p.timers[k]>0?"     Осталось "+TimeText(p.timers[k]):""),254,42);
            if(buy)Do(0,p.unlocked>=a.world?"Купить 3 шт. за "+a.price:"С мира "+(a.world+1),p.unlocked>=a.world?()=>Act(game.Buy(k)):null,true,0);
            if(a.minutes>0||k>=10&&k<=12)Do(buy?1:0,p.bag[k]<1?"Нет в сумке":a.minutes>0?"Выпить":p.bait==k?"Снять":"Насадить",p.bag[k]>0?()=>Act(game.Use(k)):null,!buy);
            if(!buy)Do(2,"Садок   "+p.fish.Count,OpenCreel,false,17);
        }
        int FeaturedIndex(){
            int k=choice>=0&&choice<recent.Count?p.fish.IndexOf(recent[choice]):-1;
            return k<0?Max(0,p.fish.Count-1):k;
        }
        void OpenCreel(){Open(Page.Bag);sheetPage=1;Select(FeaturedIndex());}
        void Specimen(Catch c){
            var s=Fish[c.species];
            Jewel(427,114,433,42,s.name,25,s.rarity,false,true,true);
            FishPortrait(c,415,146+Sin(anim*1.6f)*2,196,131);
            QualityLines(620,160,235,s.rarity,c.mutation,18,true);
            Label(620,217,106,33,$"{c.kg:0.#} кг",18,paper);
            Icon(0,736,220,26);
            Label(770,217,93,33,(game.Price(c)*(page==Page.Wares?2:1)).ToString(),18,gold);
            Note(s.description,263,44);
        }
        void CatchView(){
            bool shop=page==Page.Market,mut=page==Page.Mutation;
            RowsView(p.fish.Count,i=>(p.fish[i].favorite?"•   ":"")+Fish[p.fish[i].species].name+"    "+p.fish[i].kg.ToString("0.#")+" кг",null,i=>QualityOf(p.fish[i]),i=>p.fish[i]);
            int k=selected;
            if(p.fish.Count>0){
                var c=p.fish[k];Specimen(c);
                if(mut){
                    Do(0,"Свиток  22%   ×"+p.bag[1],p.bag[1]>0?()=>MutateAt(k,false):null,false,3);
                    Do(1,"Великий  100%   ×"+p.bag[2],p.bag[2]>0?()=>MutateAt(k,true):null,true,4);
                    Note(c.mutation>=0?"Новая мутация заменит прежнюю.":"",355,41);
                }else{
                    Do(0,c.favorite?"Снять отметку":"Оставить в садке",()=>{c.favorite=!c.favorite;focus=down=-1;Save();},false,26);
                    if(shop){
                        Do(1,"Продать за "+game.Price(c),!c.favorite?()=>Act(game.Sell(k)):null,false,0);
                        long total=game.SaleTotal();
                        Do(2,"Продать всё за "+total,total>0?()=>Act(game.Sell()):null,true,0);
                    }
                }
            }else{
                Heading(mut?"Свитки мутаций":"Улов");
                Note(mut?"Свитки есть у торговца и под водой.":"Рыба с ракушкой останется в садке.");
            }
            if(shop)Do(3,"Купить товары",()=>Open(Page.Wares),false,17);
            if(!shop&&!mut)Do(3,"В сумку",()=>Open(Page.Bag));
        }
        void MutateAt(int k,bool great){
            int old=p.fish[k].mutation;
            string msg=game.Mutate(k,great);
            if(old==p.fish[k].mutation)Act(msg);
            else {focus=down=-1;noticeTime=0;Sound(5);Save();}
        }
        void MarketView(){
            RowsView(7,i=>i<4?Items[i+1].name:Fish[game.Stock(i-4).species].name,i=>i<4?Items[i+1].icon:-1,
                i=>i<4?Items[i+1].rarity:QualityOf(game.Stock(i-4)),i=>i<4?null:game.Stock(i-4));
            int k=selected+1;
            if(k<=4){
                var a=Items[k];Jewel(427,114,439,41,a.name,25,a.rarity,false,true,true);
                Icon(a.icon,425,167,84);
                QualityLines(522,158,316,a.rarity);
                Label(520,187,337,72,a.description,17,shell,false,false,true);
                Note("В сумке   "+p.bag[k],256,44);
                Do(0,p.unlocked<a.world?"С мира "+(a.world+1):"Купить за "+a.price,p.unlocked<a.world?null:()=>Act(game.Buy(k)),true,0);
            }else{
                var c=game.Stock(k-5);
                Specimen(c);
                Do(0,"Купить за "+game.Price(c)*2,()=>Act(game.BuyFish(k-5)),true,0);
            }
            Do(1,"К продаже рыбы",()=>Open(Page.Market));
        }
        void RodView(){
            bool shop=page==Page.Rods,ench=page==Page.Enchant;
            RowsView(Rods.Length,i=>Rods[i].name+(i==p.rod?"   •":""),i=>p.rods[i].owned?16:-1);
            int k=selected;
            var r=Rods[k];var a=p.rods[k];var s=game.RodStats(k);
            Heading(r.name);
            Pic(rods,k,0,420,148,128,96);
            Label(556,152,311,86,$"Рыб   {s.slots}    {s.kg:0.#} кг    {s.range:0.#} м вдаль\nГлубина {s.depth:0.#} м    Удача ×{s.luck:0.##}\nПродажа ×{s.sale:0.##}    Опыт ×{s.xp:0.##}",16,shell,false,false,true);
            void CharmLine(int n,int y){
                if(n<0){Label(428,y,430,27,"Свободно",15,seafoam);return;}
                var ch=Charms[n];
                Jewel(428,y,430,28,Rarities[ch.rarity]+"   ·   "+ch.name+"   "+ch.description,16,ch.rarity);
            }
            if(a.owned&&(a.first>=0||ench)){CharmLine(a.first,244);CharmLine(a.second,275);}
            else Note(r.description,244,56);
            if(!a.owned){
                if(shop&&r.price>=0)Do(0,r.world>p.unlocked?"С мира "+(r.world+1):"Купить за "+r.price,r.world<=p.unlocked?()=>Act(game.Equip(k)):null,true,0);
                else Note(r.price<0?"Особая награда":"Продаётся в лавке удочек.",320,46);
            }else if(p.rod!=k)Do(0,"Взять в руки",()=>Act(game.Equip(k)),true,16);
            else if(ench){
                Do(0,"Камень    ×"+p.bag[3],!s.locked&&p.bag[3]>0?()=>Act(game.Enchant(false)):null,true,5);
                Do(1,"Улучшенный    ×"+p.bag[4],!s.locked&&p.bag[4]>0?()=>Act(game.Enchant(true)):null,false,6);
                Note(s.locked?"Новые чары недоступны.":"Есть риск проклятия.",353,44);
            }else if(shop){
                for(int j=0;j<3;j++){
                    int axis=j,cost=game.UpgradeCost(j);
                    Do(j,Upgrades[j]+(cost>0?" +10%   "+cost:"   предел"),cost>0?()=>Act(game.Upgrade(axis)):null,false,0);
                }
                if(k==0&&(s.noLoot||s.locked))Do(3,"Заменить за 1",()=>Act(game.Replace()));
                else if(p.world==ReelWorld&&!p.autoOwned)Do(3,"Автолов   "+AutoPrice,()=>Act(game.BuyAuto()),true,27);
            }else Note("В руках",320,42);
        }
        void Reborn(){
            Label(90,147,269,145,"Сбросятся монеты, улов, купленные снасти и доступ к мирам. Останутся уровень, атлас, достижения и рекорды.",18,ink,false,false,true);
            Button(103,322,245,45,"Остаться",()=>Open(Page.Travel),true);
            Pic(rods,Heirloom,0,454,119,128,96);
            Pic(rods,Heirloom+1,0,640,119,128,96);
            Note("Две удочки с двойными чарами, зелья и наживка. Бонус к удаче, опыту и цене улова   "+RoundToInt(CircuitBonus(p.rebirths+1)*100)+"%.",219,92);
            Button(484,322,287,45,"Начать новый круг",()=>{auto=false;string msg=game.Rebirth();Open(Page.None);Act(msg);});
        }
        void Settings(){
            var o=p.options;
            string Flag(bool b)=>b?"Вкл":"Выкл";
            void Setting(int i,string text,Action change){
                bool left=i<6;
                Button(left?79:426,119+i%6*41,left?286:438,36,text,change==null?null:()=>{change();o.Apply(i<=1);Save();},i==6&&o.rays||i==7&&o.experimental);
            }
            Setting(0,$"Разрешение    {Options.Width[o.size]} × {Options.Width[o.size]*9/16}",()=>o.size=(o.size+1)%Options.Width.Length);
            Setting(1,"Полный экран    "+Flag(o.fullscreen),()=>o.fullscreen=!o.fullscreen);
            Setting(2,"Лимит кадров    "+(Options.Limit[o.fps]<0?"Без лимита":Options.Limit[o.fps].ToString()),()=>o.fps=(o.fps+1)%Options.Limit.Length);
            Setting(3,"Звук    "+(10*o.volume)+"%",()=>o.volume=(o.volume+10)%11);
            Setting(4,"Крупный текст    "+Flag(o.large),()=>o.large=!o.large);
            Setting(5,"Подсказки    "+Flag(o.guide),()=>o.guide=!o.guide);
            if(CanTrace)Setting(6,"RTX    "+Flag(o.rays),()=>o.rays=!o.rays);
            else Setting(6,"RTX недоступен",null);
            Setting(7,"Экспериментальная графика    "+Flag(o.experimental),()=>o.experimental=!o.experimental);
            Setting(8,"Меньше движения    "+Flag(o.quiet),()=>o.quiet=!o.quiet);
            Setting(9,"Помощь при ловле    "+Flag(o.assisted),()=>o.assisted=!o.assisted);
            Setting(10,"Контраст крючка и шкал    "+Flag(o.contrast),()=>o.contrast=!o.contrast);
            if(o.experimental)Label(426,323,438,35,"Высокая нагрузка на видеокарту",15,gold,false,true);
            Button(79,367,286,35,"Продолжить",()=>Open(Page.None),true);
            Button(427,367,438,35,exitAnyway?"Выйти без сохранения":"Сохранить и выйти",()=>{
                if(exitAnyway||Save())Application.Quit();
                else {exitAnyway=true;focus=down=-1;}
            });
        }
    }
}
