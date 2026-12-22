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
            "Идите вправо клавишами A и D или стрелками. У правого края причала можно рыбачить. Лавки стоят левее. Подойдите к вывеске и нажмите E.",
            "Зажмите пробел. Когда стрелка войдёт в светлый участок, отпустите. Удачный бросок удвоит глубину и дальность. Там водятся более редкие рыбы.",
            "Ведите крючок мышью или клавишами A и D. На спуске присмотритесь к добыче. На подъёме коснитесь её крючком. Пробел ускорит подъём.",
            "У поверхности несколько раз нажмите пробел. Дойдите до светлого деления, чтобы сохранить весь улов. Даже без нажатий останется хотя бы половина рыб.",
            "В лавке с рыбой можно продать улов. Пометьте любимых рыб, чтобы они остались в садке. В соседних лавках продают наживку и снасти. Зелья и приманки лежат в сумке (I).",
            "Для переезда нужны монеты и билет из воды. Касса слева у края леса. Обратная дорога бесплатна. В четвёртом мире продают катушку для автолова (F). В десятом можно начать новый круг.",
            "Во время Цветения, Красной луны и Звёздного дождя ищите особую рыбу. За первый улов каждого события полагается своя удочка. День длится 12 минут, ночь 8 минут.",
            "Со второго мира слева от лавки удочек стоит стол чар. Камень меняет первые чары. Улучшенный добавит недостающие или заменит обе пары. Проклятие может запретить чары или находки.",
            "Выберите рыбу у аквариума и потратьте свиток. Удачная мутация заменяет прежнюю и меняет окрас, массу и цену. Великий свиток срабатывает всегда.",
            "Esc открывает настройки. Можно упростить заброс и вытягивание, увеличить текст и уменьшить движение. Tab и Shift+Tab перемещают фокус. Enter или пробел выбирают действие. Esc закрывает дневник."
        };
        void BookView(){
            Bar(-1000,-1000,2960,2540,RGB(0x0a1c2b,132));
            Frame(53,38,854,437,true);
            Cut(57,42,846,61,deep,5);
            Label(81,48,530,43,titles[(int)page],30,shell,true);
            Icon(0,636,57,30);Label(671,51,123,40,p.coins.ToString(),20,gold);
            Button(796,54,86,34,"Esc",()=>{Save();Open(Page.None);});
            if(page==Page.Settings)Settings();
            else if(page==Page.Reborn)Reborn();
            else Body();
            Bar(76,408,808,2,RGB(0xb48551));
            for(int i=0;i<tabs.Length;i++){
                var a=tabs[i];
                Button(77+i*135,420,129,36,titles[(int)a],()=>Open(a),page==a);
            }
        }
        void Heading(string s)=>Label(427,114,437,41,s,25,ink,true);
        void Note(string s,int y=158,int height=80)=>Label(428,y,430,height,s,17,ink,false,false,true);
        void Do(int i,string s,Action action,bool key=false,int icon=-1){
            Button(427+i%2*222,316+i/2*43,214,36,s,action,key,icon);
        }
        void RowsView(int count,Func<int,string> name,Func<int,int> ico=null){
            selected=Clamp(selected,0,Max(0,count-1));first=selected/Rows*Rows;
            Bar(392,119,2,274,RGB(0xc49360));
            if(count==0){Label(82,159,280,112,"Садок пуст.\nРыбачить можно с правого края причала.",18,rust,false,true,true);return;}
            for(int j=first;j<Min(count,first+Rows);j++){
                int k=j;
                Button(78,116+(j-first)*40,289,36,name(k),()=>Select(k),selected==k,ico==null?-1:ico(k),true);
            }
            if(count>Rows){
                Button(78,362,85,32,"Назад",first>0?()=>Select(first-Rows):(Action)null);
                Label(166,362,114,32,$"{first/Rows+1} / {(count+Rows-1)/Rows}",16,ink,false,true);
                Button(282,362,85,32,"Далее",first+Rows<count?()=>Select(first+Rows):(Action)null);
            }
        }
        void Body(){
            switch(page){
                case Page.Guide:
                    RowsView(guide.Length,i=>guide[i]);
                    Heading(guide[selected]);Note(lessons[selected],164,124);
                    Note("Прогресс записывается автоматически.",338,40);break;
                case Page.Bag:case Page.Bait:if(sheetPage==1)CatchView();else ItemsView();break;
                case Page.Market:case Page.Mutation:CatchView();break;
                case Page.Wares:MarketView();break;
                case Page.Gear:case Page.Rods:case Page.Enchant:RodView();break;
                case Page.Diary:
                    RowsView(34,i=>{
                        int n=SpeciesId(atlasWorld,i);
                        return p.album[n]>0?Fish[n].name:i>=31?Events[i-31]:"Неизвестный вид  "+(i+1);
                    });
                    int id=SpeciesId(atlasWorld,selected);
                    var sp=Fish[id];
                    bool seen=p.album[id]>0;
                    Heading(seen?sp.name:"Запись "+(selected+1));
                    if(seen)Pic(fish,sp.col,sp.row,423,162,171,114);
                    Label(seen?600:430,158,seen?265:422,120,seen?$"{Rarities[sp.rarity]}\nПоймано   {p.album[id]}\nРекорд   {p.record[id]:0.#} кг":Rarities[sp.rarity]+(selected>=31?"   ·   "+Events[selected-31]:"")+"\nОт "+sp.min+" до "+sp.max+" кг",17,ink,false,false,true);
                    Note(seen?sp.description:"Поймайте рыбу, чтобы открыть запись.",270,40);
                    Note(Worlds[atlasWorld],309,42);
                    Do(2,"Предыдущий мир",()=>{atlasWorld=(atlasWorld+9)%10;Select(0);});
                    Do(3,"Следующий мир",()=>{atlasWorld=(atlasWorld+1)%10;Select(0);});break;
                case Page.Goals:
                    RowsView(Goals.Length,i=>Goals[i].name,i=>p.achieved[i]?25:-1);
                    var g=Goals[selected];
                    Heading(g.name);Note(g.description);
                    Icon(Items[g.reward].icon,420,240,54);
                    Note((p.achieved[selected]?"Получено   ":"Награда   ")+Items[g.reward].name,293,38);
                    Note($"Уровень {p.level}     {p.xp} / {game.XpNeed} XP     Рыб поймано   {p.caught}",342,45);break;
                case Page.Travel:
                    RowsView(Worlds.Length,i=>(i+1)+".   "+Worlds[i],i=>i==p.world?26:-1);
                    Heading(Worlds[selected]);
                    Note(selected<=p.unlocked?"Билет больше не нужен. Сюда можно вернуться бесплатно.":$"Переезд стоит {Fares[selected]} монет. Нужен один билет из воды.\nБилетов в сумке   {p.bag[0]}");
                    Note($"Круг   {p.rebirths+1}     Доступно миров   {p.unlocked+1} / 10",247,40);
                    Do(0,selected==p.world?"Вы здесь":selected>p.unlocked+1?"Сначала мир "+selected:selected<=p.unlocked?"Вернуться":"Купить переезд",selected==p.world||selected>p.unlocked+1?null:()=>{
                        Act(game.Travel(selected));
                        if(p.world==selected){auto=false;Open(Page.None);}
                    },true,2);
                    if(p.unlocked==9)Do(1,"Новый круг",()=>Open(Page.Reborn));break;
            }
        }
        void ItemsView(){
            bool buy=page==Page.Bait;
            int start=buy?10:0;
            RowsView(buy?3:Items.Length,i=>Items[start+i].name+"   ×"+p.bag[start+i]+(p.bait==start+i?"   •":""),i=>Items[start+i].icon);
            int k=start+selected;
            var a=Items[k];
            Heading(a.name);
            Icon(a.icon,420,159,83);
            Label(516,150,342,95,a.description,18,ink,false,false,true);
            Note(Rarities[a.rarity]+(a.minutes>0?$"    {a.minutes} мин":"")+(p.timers[k]>0?"     Осталось "+TimeText(p.timers[k]):""),252,39);
            if(buy)Do(0,p.unlocked>=a.world?"Купить 3 шт. за "+a.price:"С мира "+(a.world+1),p.unlocked>=a.world?()=>Act(game.Buy(k)):null,true,0);
            if(a.minutes>0||k>=10&&k<=12)Do(buy?1:0,p.bag[k]<1?"Нет в сумке":a.minutes>0?"Выпить":p.bait==k?"Снять":"Насадить",p.bag[k]>0?()=>Act(game.Use(k)):null,!buy);
            if(!buy)Do(2,"Садок   "+p.fish.Count,()=>{Open(Page.Bag);sheetPage=1;});
        }
        void CatchView(){
            bool shop=page==Page.Market,mut=page==Page.Mutation;
            RowsView(p.fish.Count,i=>(p.fish[i].favorite?"•   ":"")+Fish[p.fish[i].species].name+"    "+p.fish[i].kg.ToString("0.#")+" кг");
            int k=selected;
            if(p.fish.Count>0){
                var c=p.fish[k];var s=Fish[c.species];
                Heading(s.name);
                FishPortrait(c,422,146,182,122);
                Label(616,154,247,99,$"{Rarities[s.rarity]}\n{c.kg:0.#} кг   ·   {game.Price(c)} мон.\n"+(c.mutation>=0?Mutations[c.mutation]+"  ×"+Multiplier[c.mutation].ToString("0.##"):"Без мутации"),17,ink,false,false,true);
                Note(s.description,260,47);
                if(mut){
                    Do(0,"Свиток  22%   ×"+p.bag[1],p.bag[1]>0?()=>Act(game.Mutate(k,false)):null,false,3);
                    Do(1,"Великий  100%   ×"+p.bag[2],p.bag[2]>0?()=>Act(game.Mutate(k,true)):null,true,4);
                    Note("Одна мутация на рыбу. Новая заменит старую.",355,41);
                }else{
                    Do(0,c.favorite?"Снять отметку":"Оставить в садке",()=>{c.favorite=!c.favorite;Save();},false,26);
                    if(shop){
                        Do(1,"Продать за "+game.Price(c),!c.favorite?()=>Act(game.Sell(k)):null,false,0);
                        long total=game.SaleTotal();
                        Do(2,"Продать всё за "+total,total>0?()=>Act(game.Sell()):null,true,0);
                    }
                }
            }else{
                Heading(mut?"Свитки мутаций":"Улов");
                Note(mut?"Свиток можно найти под водой или купить у торговца.":"В садок попадает вся пойманная рыба. Помеченную ракушкой рыбу торговец оставит вам.");
            }
            if(shop)Do(3,"Купить товары",()=>Open(Page.Wares),false,17);
            if(!shop&&!mut)Do(3,"В сумку",()=>Open(Page.Bag));
        }
        Texture2D portrait;
        int portraitKey=-1;
        void FishPortrait(Catch c,int x,int y,int w,int h){
            var s=Fish[c.species];
            if(c.mutation<0){Pic(fish,s.col,s.row,x,y,w,h);return;}
            int code=c.species*16+c.mutation;
            if(portraitKey!=code){
                if(!portrait)portrait=new Texture2D(48,32,TextureFormat.RGBA32,false){filterMode=FilterMode.Point};
                var paint=fish.t.GetPixels(s.col*48,fish.rows-(1+s.row)*32,48,32);
                for(int i=0;i<paint.Length;i++)paint[i]=Dye(paint[i],c.mutation,i%48,i/48,0);
                portrait.SetPixels(paint);portrait.Apply();portraitKey=code;
            }
            GUI.DrawTexture(Box(x,y,w,h),portrait);
        }
        void MarketView(){
            RowsView(7,i=>i<4?Items[i+1].name:Fish[game.Stock(i-4).species].name,i=>i<4?Items[i+1].icon:-1);
            int k=selected+1;
            if(k<=4){
                var a=Items[k];Heading(a.name);Note(a.description);
                Note("В сумке   "+p.bag[k],250,44);
                Do(0,p.unlocked<a.world?"С мира "+(a.world+1):"Купить за "+a.price,p.unlocked<a.world?null:()=>Act(game.Buy(k)),true,0);
            }else{
                var c=game.Stock(k-5);
                Heading(Fish[c.species].name);FishPortrait(c,437,156,165,110);
                Note($"Вес   {c.kg:0.#} кг. Покупки не попадают в атлас.",260,45);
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
            Note(r.description,151,35);
            Note($"До {s.slots} рыб   ·   {s.kg:0.#} кг   ·   {s.range:0.#} м вдаль   ·   {s.depth:0.#} м вглубь\nУдача ×{s.luck:0.##}    Продажа ×{s.sale:0.##}    Опыт ×{s.xp:0.##}",184,56);
            string CharmLine(int n)=>n<0?"Свободно":Charms[n].name+"   "+Charms[n].description;
            Note(CharmLine(a.first)+"\n"+CharmLine(a.second),239,66);
            if(!a.owned){
                if(shop&&r.price>=0)Do(0,r.world>p.unlocked?"С мира "+(r.world+1):"Купить за "+r.price,r.world<=p.unlocked?()=>Act(game.Equip(k)):null,true,0);
                else Note(r.price<0?"Особая награда":"Продаётся в лавке удочек.",320,46);
            }else if(p.rod!=k)Do(0,"Взять в руки",()=>Act(game.Equip(k)),true,16);
            else if(ench){
                Do(0,"Камень    ×"+p.bag[3],!s.locked&&p.bag[3]>0?()=>Act(game.Enchant(false)):null,true,5);
                Do(1,"Улучшенный    ×"+p.bag[4],!s.locked&&p.bag[4]>0?()=>Act(game.Enchant(true)):null,false,6);
                Note(s.locked?"Новые чары недоступны.":"Есть риск проклятия. Камни продаёт торговец.",353,44);
            }else if(shop){
                for(int j=0;j<3;j++){
                    int axis=j,cost=game.UpgradeCost(j);
                    Do(j,Upgrades[j]+(cost>0?" +10%   "+cost:"   предел"),cost>0?()=>Act(game.Upgrade(axis)):null,false,0);
                }
                if(k==0&&(s.noLoot||s.locked))Do(3,"Заменить за 1",()=>Act(game.Replace()));
                else if(p.world==3&&!p.autoOwned)Do(3,"Автолов   "+AutoPrice,()=>Act(game.BuyAuto()),true,27);
            }else Note("Эта удочка у вас в руках.",320,42);
        }
        void Reborn(){
            Label(114,122,731,147,"Начните с Ивовой заводи и 35 монет. Улов, купленные снасти, вещи и доступ к мирам сбросятся. Уровень, атлас и достижения останутся.\n\nВы получите «Маяк» и «Серебряную нить» с двумя чарами, запас зелий и наживки. К опыту, удаче и цене улова добавится постоянная прибавка.",18,ink,false,false,true);
            Button(184,316,260,45,"Остаться",()=>Open(Page.Travel),true);
            Button(497,316,270,45,"Начать новый круг",()=>{auto=false;Act(game.Rebirth());Open(Page.None);});
        }
        void Settings(){
            var o=p.options;
            string Flag(bool b)=>b?"Вкл":"Выкл";
            void Setting(int i,string text,Action change){
                Button(80+i%2*405,119+i/2*45,383,37,text,()=>{change();o.Apply(i<=1);Save();});
            }
            Setting(0,$"Разрешение    {Options.Width[o.size]} × {Options.Width[o.size]*9/16}",()=>o.size=(o.size+1)%Options.Width.Length);
            Setting(1,"Полный экран    "+Flag(o.fullscreen),()=>o.fullscreen=!o.fullscreen);
            Setting(2,"Лимит кадров    "+(Options.Limit[o.fps]<0?"Без лимита":Options.Limit[o.fps].ToString()),()=>o.fps=(o.fps+1)%Options.Limit.Length);
            Setting(3,"Звук    "+(10*o.volume)+"%",()=>o.volume=(o.volume+10)%11);
            Setting(4,"Меньше движения    "+Flag(o.quiet),()=>o.quiet=!o.quiet);
            Setting(5,"Помощь при ловле    "+Flag(o.assisted),()=>o.assisted=!o.assisted);
            Setting(6,"Крупный текст    "+Flag(o.large),()=>o.large=!o.large);
            Setting(7,"Подсказки    "+Flag(o.guide),()=>o.guide=!o.guide);
            Button(80,350,383,40,"Продолжить",()=>Open(Page.None),true);
            Button(485,350,383,40,"Сохранить и выйти",()=>{Save();Application.Quit();});
        }
    }
}
