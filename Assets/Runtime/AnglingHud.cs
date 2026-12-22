using System;
using UnityEngine;
using static UnityEngine.Mathf;
using static Relax.Book;
namespace Relax
{
    sealed partial class Jetty
    {
        float landingUntil,catchUntil;
        Catch flashed;
        int choice;
        string bonus;
        void Highlight(Catch c){
            if(flashed!=null&&age<catchUntil-.4f&&Importance(flashed)>Importance(c))return;
            flashed=c;catchUntil=age+1.65f;
        }
        void ShowLanding(string result){
            flashed=null;
            if(recent.Count==0){Say("Крючок пуст");return;}
            choice=0;
            for(int i=1;i<recent.Count;i++){
                var next=recent[i];var current=recent[choice];
                if(next.IsFish!=current.IsFish?next.IsFish:Importance(next)>Importance(current))choice=i;
            }
            int index=result.IndexOf(" · ",StringComparison.Ordinal);
            bonus=game.LastRod>=0?Rods[game.LastRod].name:index>=0?result.Substring(index+3):"";
            landingUntil=age+6.6f;
            noticeTime=0;
        }
        void SmallTab(float x,int tab,string shortcut,Action go){
            const int y=481;
            int i=Hit(x,y,44,44,titles[(int)tabs[tab]],go);
            bool hover=Pointed(i);
            Frame(x,y,44,44,hover?pressed:brass,11);
            Pic(ticks,tab,0,x+6,y+(down==i?9:6),31,31);
            if(hover){
                string title=shortcut+"   "+titles[(int)tabs[tab]];
                float cx=Min(797,x-56);
                Frame(cx,y-39,148,34,keycap,9);
                Label(cx+9,y-39,130,34,title,15,shell,false,true);
            }
        }
        void Hud(){
            if(phase==Phase.Walk){
                Frame(15,14,207,43);
                Icon(p.clock<720?20:21,25,20,29);
                Label(59,15,149,39,Worlds[p.world],19,shell,true);
                Frame(747,14,198,43);
                Icon(1,757,23,23);
                Label(783,16,57,27,"Ур. "+p.level,15,shell);
                Bar(784,43,47,3,pine);Bar(784,43,47*Clamp01(p.xp/(float)game.XpNeed),3,seafoam);
                Icon(0,838,22,25);Label(867,14,63,42,p.coins.ToString(),17,gold);
                if(game.Event>=0){
                    Frame(366,14,228,41);Icon(game.Event+22,377,21,26);
                    Label(409,14,172,40,Events[game.Event]+"   "+TimeText(game.EventLeft),16,shell);
                }
                if(Station>=0){
                    float x=Clamp((docks[Station]-cam)*2,109,851);
                    int k=Station;
                    int btn=Hit(x-82,131,164,37,titles[(int)stations[k]],()=>Open(stations[k]));
                    Frame(x-82,131,164,37,Pointed(btn)?keycap:brass,10);
                    Label(x-71,131,142,36,"E   "+titles[(int)stations[k]],17,gold,false,true);
                }
                bool landed=age<landingUntil&&recent.Count>0;
                if(landed)Landing();
                else if(p.options.guide&&Station<0||auto){
                    string tip=auto?"F   Автолов":X>=895?"Пробел   Заброс":X>738?"A   Лавки       D   Пирс":"A   D   Идти";
                    Frame(18,484,178,38,brass,11);
                    Label(28,484,158,37,tip,16,shell,false,true);
                }
                if(p.options.guide){
                    SmallTab(755,0,"I",()=>Open(Page.Bag));
                    SmallTab(804,2,"J",()=>Open(Page.Diary));
                    SmallTab(853,4,"H",()=>Open(Page.Guide));
                    SmallTab(902,5,"Esc",()=>Open(Page.Settings));
                }
                int left=18;
                for(int i=0;i<Items.Length;i++){
                    if(i!=p.bait&&p.timers[i]<=0)continue;
                    Frame(left,64,68,31,brass,9);
                    Icon(Items[i].icon,left+5,68,22);
                    Label(left+28,64,34,30,i==p.bait?"×"+p.bag[i]:TimeText(p.timers[i]),13,paper);
                    left+=70;
                }
            }else if(phase==Phase.Charge)CastDial();
            else if(wet)Below();
            else if(phase==Phase.Reel)ReelMeter();
        }
        void Landing(){
            int n=recent.Count;
            var c=recent[choice];
            int tier=QualityOf(c);
            float lift=p.options.quiet?0:SmoothStep(0,1,1-Clamp01(phaseAge*5))*9;
            float y=391+lift;
            Frame(18,y,441,132,brass,17);
            float shift=p.options.quiet?0:Sin(anim*2)*2;
            FishPortrait(c,25,y+8+shift,119,79);
            Jewel(147,y+9,215,27,CatchName(c),22,tier,false,true);
            QualityLines(147,y+35,201,tier,c.mutation,17);
            if(c.IsFish)Label(359,y+12,82,24,$"{c.kg:0.#} кг",16,shell,false,true);
            if(game.LastXp>0)Label(349,y+39,102,22,"+"+game.LastXp+" XP",16,seafoam,false,true);
            if(bonus.Length>0)Label(329,y+62,113,19,bonus,13,gold,false,true);
            Bar(33,y+84,410,1,RGB(0x916045));
            int start=choice/8*8;
            for(int i=start;i<Min(n,start+8);i++){
                int k=i;var item=recent[k];
                float xx=32+(i-start)*44;
                int id=Hit(xx,y+88,42,33,CatchName(item),()=>{choice=k;landingUntil=age+6.6f;});
                if(i==choice||Pointed(id))Frame(xx,y+88,42,33,Pointed(id)?pressed:keycap,8);
                FishPortrait(item,xx+1,y+91,40,26);
                Bar(xx+6,y+119,30,2,Tone(QualityOf(item),anim,.25f,false));
            }
            if(n>8)Button(380,y+89,66,33,(start/8+1)+" / "+CeilToInt(n/8f),()=>{choice=start+8>=n?0:start+8;landingUntil=age+6.6f;});
            else Button(383,y+89,61,33,"C",OpenCreel,false,17);
        }
        void Below(){
            Frame(15,14,194,61,brass,12);
            Icon(15,26,21,24);
            Label(54,16,144,31,$"{fishCount}/{pole.slots}    {load:0.#}/{pole.kg:0.#} кг",16,shell);
            float fy=53;
            float dir=phase==Phase.Down?1:-1;
            Bar(36,fy-6,2,12,gold);
            for(int i=0;i<5;i++){Bar(36-i,fy+dir*(5-i),2,2,gold);Bar(36+i,fy+dir*(5-i),2,2,gold);}
            Label(54,41,134,25,$"{(hy-Sea)/14:0.#} м   /   {depth:0.#} м",15,seafoam);
            if(p.options.guide){
                Frame(761,14,184,39,brass,11);Label(771,14,164,38,"Пробел   Поднять",16,gold,false,true);
                if(p.casts<2){
                    Frame(354,485,252,37,brass,11);
                    Label(367,485,226,36,phase==Phase.Down?"Спуск   ·   Мышь или A D":"Подъём   ·   Ловите рыбу",16,shell,false,true);
                }
            }
            if(flashed!=null&&catchUntil>age){
                int tier=QualityOf(flashed);
                bool has=flashed.mutation>=0;
                int y=has?425:449;
                Frame(18,y,305,has?94:70);
                FishPortrait(flashed,26,y+(has?19:8),80,54);
                Jewel(107,y+10,202,24,CatchName(flashed),18,tier,false,true);
                QualityLines(107,y+34,200,tier,flashed.mutation,16);
            }
        }
        void CastDial(){
            const float x=332,y=43;
            GUI.DrawTexture(Box(x,y,296,196),dial);
            const float cx=x+148,cy=y+144;
            float width=p.options.assisted?.20f:.115f;
            float l=.69f-width,r=.69f+width;
            for(int i=0;i<=96;i++){
                float a=PI*Lerp(l,r,i/96f);
                for(int j=0;j<4;j++){
                    float radius=99+4*j;
                    Color c=j==0?RGB(0x04796d):j==3?RGB(0xd2ffae):j==1?RGB(0x36d793):RGB(0x7cffad);
                    if(p.options.contrast)c=j%2==0?RGB(0x238c56):shell;
                    Bar(cx-Round(Cos(a)*radius)-2,cy-Round(Sin(a)*radius)-2,4,4,c);
                }
            }
            for(int i=0;i<2;i++){
                float a=PI*(i==0?l:r);
                for(int j=96;j<=116;j+=2)Bar(cx-Round(Cos(a)*j)-1,cy-Round(Sin(a)*j)-1,3,3,gold);
            }
            float angle=Needle*PI;
            for(int i=13;i<=104;i+=2){
                float xx=cx-Round(Cos(angle)*i),yy=cy-Round(Sin(angle)*i);
                int b=i<64?3:2;
                Bar(xx-b-1,yy-b-1,2*b+2,2*b+2,RGB(0x632a24));
            }
            for(int i=13;i<=103;i+=2){
                float xx=cx-Round(Cos(angle)*i),yy=cy-Round(Sin(angle)*i);
                int b=i<64?2:1;
                Bar(xx-b,yy-b,2*b+1,2*b+1,i<66?gold:shell);
            }
            Label(x+79,y+155,138,29,Good?"Сила  ×2":"Сила  ×1",21,Good?seafoam:gold,true,true);
        }
        void ReelMeter(){
            const float x=246,y=57;
            GUI.DrawTexture(Box(x,y,468,108),winder);
            float progress=Clamp01(reel/.84f);
            float goal=Round(344*.84f);
            Bar(x+92,y+38,goal,24,RGB(0x9b3c39));
            Bar(x+92+goal,y+38,344-goal,24,RGB(0x31c888));
            Bar(x+92,y+38,reel*344,24,RGB(0xff9a51));
            Bar(x+92,y+40,reel*344,4,RGB(0xffdd83));
            for(int j=0;j<344;j+=12)Bar(x+92+j,y+55,2,7,RGB(0x612c35,138));
            for(int j=0;j<48;j+=9)Bar(x+96+goal+j,y+40,3,19,p.options.contrast?shell:RGB(0x92ffc1));
            float xx=x+92+Round(344*reel);
            Bar(xx-5,y+32,10,37,ink);Bar(xx-3,y+33,6,34,shell);
            for(int j=0;j<5;j++)Bar(xx-9+2*j,y+27+2*j,18-j*4,2,gold);
            float remaining=Clamp01(1-phaseAge/4.5f);
            if(!p.options.quiet){
                for(int i=0;i<5;i++){
                    float a=PI*2*i/5+progress*PI*2.35f;
                    Bar(x+44+Round(Cos(a)*19),y+48+Round(Sin(a)*19),4,4,gold);
                }
            }
            for(int k=0;k<37;k++){
                float a=2*PI*k/37;
                Bar(x+46+Round(Cos(a)*32)-2,y+50+Round(Sin(a)*32)-2,4,4,k/37f<remaining?gold:ink);
            }
            Label(x+109,y+67,221,31,p.options.assisted?"Держите пробел":"Нажимайте пробел",17,shell,false,true);
            Label(x+338,y+67,95,31,RoundToInt(50+50*progress)+"%",20,gold,true,true);
        }
    }
}
