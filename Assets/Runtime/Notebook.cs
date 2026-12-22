using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using static Relax.Book;
namespace Relax
{
    enum Page {None, Travel, Mutation, Enchant, Rods, Bait, Market, Bag, Diary, Goals, Settings, Reborn, Guide, Wares, Gear}
    sealed partial class Jetty
    {
        static readonly Page[] stations={Page.Travel,Page.Mutation,Page.Enchant,Page.Rods,Page.Bait,Page.Market};
        static readonly string[] titles={"","Переезд","Мутации","Стол чар","Удочки","Приманки","Торговец","Сумка","Атлас рыб","Достижения","Настройки","Новый круг","Как играть","Прилавок","Снасти"};
        static readonly Color32 ink=RGB(0x182634),pine=RGB(0x20444a),deep=RGB(0x10232e),paper=RGB(0xffedcc),shell=RGB(0xfff8e1),gold=RGB(0xffce73),seafoam=RGB(0x9fe5c6),rust=RGB(0x783c28);
        Page page;
        struct Target {public Rect r;public string text; public Action click;}
        readonly List<Target> buttons=new List<Target>();
        int selected, focus=-1, down=-1, first,atlasWorld, sheetPage;
        const int Rows=6;
        Font titleFont,bodyFont;
        GUIStyle style;
        float unit,ox,oy;
        Rect Box(float x,float y,float w,float h)=>new Rect(Round(ox+x*unit),Round(oy+y*unit),Round(w*unit),Round(h*unit));
        Vector2 Mouse=>new Vector2(Input.mousePosition.x,Screen.height-Input.mousePosition.y);
        void Fill(Rect r,Color color){
            GUI.color=color;GUI.DrawTexture(r,Texture2D.whiteTexture);GUI.color=Color.white;
        }
        void Bar(float x,float y,float w,float h,Color c){if(w>0)Fill(Box(x,y,w,h),c);}
        void Cut(float x,float y,float w,float h,Color c,int k=4){
            Bar(x+k,y,w-k*2,h,c);Bar(x,y+k,k,h-k*2,c);Bar(x+w-k,y+k,k,h-k*2,c);
        }
        void Frame(float x,float y,float w,float h,bool light=false){
            Cut(x,y+3,w,h,RGB(0x101927,132),6);Cut(x,y,w,h,ink,6);
            Cut(x+2,y+2,w-4,h-4,light?RGB(0xcc9559):RGB(0x3f6661),5);
            Cut(x+4,y+4,w-8,h-8,light?paper:deep,4);
        }
        void Label(float x,float y,float w,float h,string text,int size,Color color,bool title=false,bool mid=false,bool wrap=false){
            if(string.IsNullOrEmpty(text))return;
            style.font=title?titleFont:bodyFont;
            style.normal.textColor=color;
            style.wordWrap=wrap;
            style.alignment=mid?TextAnchor.MiddleCenter:TextAnchor.MiddleLeft;
            Rect r=Box(x,y,w,h);
            var gc=new GUIContent(text);
            style.fontSize=RoundToInt(size*unit*(p.options.large&&!title?1.13f:1));
            while(style.fontSize>10*unit && (wrap?style.CalcHeight(gc,r.width)>r.height:style.CalcSize(gc).x>r.width))style.fontSize--;
            GUI.Label(r,gc,style);
        }
        void Pic(Sheet sheet,int col,int row,float x,float y,float w,float h){
            GUI.DrawTextureWithTexCoords(Box(x,y,w,h),sheet.t,new Rect(col*sheet.w/(float)sheet.stride,1-(row+1)*sheet.h/(float)sheet.rows,sheet.w/(float)sheet.stride,sheet.h/(float)sheet.rows));
        }
        void Icon(int id,float x,float y,float size=28)=>Pic(icons,id,0,x,y,size,size);
        bool Button(float x,float y,float w,float h,string s,Action click,bool key=false,int icon=-1,bool list=false){
            var r=Box(x,y,w,h);
            bool active=click!=null,hover=active&&r.Contains(Mouse);
            int i=buttons.Count;
            bool pointed=active&&(focus==i||hover);
            bool press=active&&down==i;
            if(active)buttons.Add(new Target{r=r,text=s,click=click});
            Color32 fill=!active?RGB(0xe4c89e):press?seafoam:pointed?shell:key?gold:list?RGB(0xf4d8ac):pine;
            if(!list||key||pointed)Cut(x,y+2,w,h,pointed?RGB(0x19867a):ink,4);
            Cut(x+1,y+1+(press?2:0),w-2,h-2,fill,3);
            if(pointed){Bar(x+5,y+5,3,h-10,pine);Bar(x+w-8,y+5,3,h-10,pine);}
            int off=icon<0?0:30;
            if(icon>=0)Icon(icon,x+10,y+h*.5f-12,24);
            Label(x+10+off,y+(press?2:0),w-20-off,h,s,16,active&&!key&&!pointed&&!list? (Color) shell : ink,false,!list);
            return pointed;
        }
        void Open(Page next){
            page=next;selected=first=sheetPage=0;focus=down=-1;buttons.Clear();atlasWorld=p.world;
            if(next==Page.Rods||next==Page.Gear){selected=p.rod;first=selected/Rows*Rows;}
            if(next==Page.Travel)Select(p.world);
            Sound(6);
        }
        void Act(string s){Say(s);Sound(6);Save();}
        void Select(int id){selected=id;first=selected/Rows*Rows;}
        void HandleMenu(){
            if(Input.GetKeyDown(KeyCode.Escape)){
                if(page==Page.None)Open(Page.Settings);
                else {Save();Open(Page.None);}
                return;
            }
            if(page==Page.None&&phase==Phase.Walk){
                if(Input.GetKeyDown(KeyCode.I))Open(Page.Bag);
                if(Input.GetKeyDown(KeyCode.J))Open(Page.Diary);
                if(Input.GetKeyDown(KeyCode.H))Open(Page.Guide);
            }
            if(page==Page.None)return;
            int n=buttons.Count;
            if(n==0)return;
            if(Input.GetKeyDown(KeyCode.Tab)||Input.GetKeyDown(KeyCode.DownArrow)||Input.GetKeyDown(KeyCode.UpArrow)){
                int d=Input.GetKey(KeyCode.LeftShift)||Input.GetKey(KeyCode.RightShift)||Input.GetKeyDown(KeyCode.UpArrow)?-1:1;
                focus=(focus<0?(d==1?0:n-1):(focus+n+d)%n);
            }
            if(focus>=n)focus=n-1;
            if((Input.GetKeyDown(KeyCode.Return)||Input.GetKeyDown(KeyCode.Space))&&focus>=0){
                buttons[focus].click();return;
            }
            if(Input.GetMouseButtonDown(0))down=buttons.FindIndex(b=>b.r.Contains(Mouse));
            if(Input.GetMouseButtonUp(0)){
                int i=down;down=-1;focus=-1;
                if(i>=0&&i<n&&buttons[i].r.Contains(Mouse))buttons[i].click();
            }
        }
        string TimeText(float seconds)=>$"{(int)seconds/60:00}:{(int)seconds%60:00}";
        void OnGUI(){
            if(Event.current.type!=EventType.Repaint||game==null)return;
            if(style==null){
                titleFont=Resources.Load<Font>("Pixel");bodyFont=Resources.Load<Font>("Text");
                style=new GUIStyle{clipping=TextClipping.Clip};
            }
            unit=Min(Screen.width/960f,Screen.height/540f);ox=(Screen.width-960*unit)*.5f;oy=(Screen.height-540*unit)*.5f;
            buttons.Clear();
            if(page==Page.None)Hud();else BookView();
            if(noticeTime>0 && notice.Length>0){
                int y=page==Page.None?68:488;
                int width=Clamp(40+notice.Length*9,228,884);
                Frame(480-width/2,y,width,42);
                Label(490-width/2,y,width-20,42,notice,17,gold,false,true);
            }
            if(journal.readOnly){Bar(0,0,960,17,rust);Label(0,0,960,17,journal.notice,13,shell,false,true);}
        }
        void Hud(){
            bool day=p.clock<720;
            if(phase==Phase.Walk){
                Frame(18,16,223,46);
                Icon(day?20:21,27,22,32);
                Label(66,18,164,40,Worlds[p.world],20,shell,true);
                Frame(719,16,222,46);
                Icon(1,730,24,24);
                Label(760,20,62,24,"Ур. "+p.level,16,shell);
                Bar(760,46,54,4,pine);Bar(760,46,54*Clamp01(p.xp/(float)game.XpNeed),4,seafoam);
                Icon(0,831,24,27);Label(862,17,70,44,p.coins.ToString(),18,gold);
                if(game.Event>=0){
                    Frame(349,16,262,42);Icon(game.Event+22,356,23);
                    Label(390,16,209,42,Events[game.Event]+"   "+TimeText(game.EventLeft),16,shell);
                }
                if(Station>=0){
                    float x=Clamp((docks[Station]-cam)*2,109,851);
                    Frame(x-104,131,208,40);
                    Label(x-99,130,198,41,"E     "+titles[(int)stations[Station]],18,gold,false,true);
                }
                if(p.options.guide||X>=895||Station>=0){
                    string tip=Station>=0?"E    Открыть лавку":X>=895?"Удерживайте пробел для заброса":X>738?"A   К лавкам       D   К краю причала":"A   D    Идти вдоль берега";
                    if(auto)tip="F    Остановить автолов";
                    Frame(303,427,354,42);
                    Label(314,426,332,42,tip,18,paper,false,true);
                }
                if(p.options.guide){
                    Frame(218,483,524,38);
                    Label(225,481,510,40,"I   Сумка      J   Атлас      H   Помощь      Esc   Настройки"+(p.autoOwned?"      F   Автолов":""),16,shell,false,true);
                }
            }else if(phase==Phase.Charge){
                Frame(368,56,224,143);
                for(int i=0;i<111;i++){
                    float a=PI*(1-i/110f);
                    Bar(476+76*Cos(a),155-76*Sin(a),8,10,Abs(i/110f-.69f)<(p.options.assisted?.20f:.115f)?seafoam:RGB(0xe36c53));
                }
                for(int i=0;i<68;i+=2)Bar(478-i*Cos(Needle*PI),157-i*Sin(Needle*PI),4,4,shell);
                Label(384,163,192,30,Good?"Сила  ×2":"Сила  ×1",21,gold,true,true);
            }else if(wet){
                Frame(16,16,194,71);
                Icon(15,26,23);Label(59,20,138,33,$"{fishCount} / {pole.slots}    {load:0.#} / {pole.kg:0.#} кг",16,shell);
                Label(31,49,164,27,$"{(hy-Sea)/14:0.#} м   из   {depth:0.#} м",16,seafoam);
                Frame(260,485,440,39);
                Label(268,485,424,38,phase==Phase.Down?"Спуск   ·   Ведите крючок мышью или A и D":"Подъём   ·   Коснитесь рыбы крючком",17,shell,false,true);
                Frame(738,16,206,39);Label(743,16,196,38,"Пробел   Вытянуть",16,gold,false,true);
            }else if(phase==Phase.Reel){
                Frame(271,76,418,113);
                Label(289,80,382,37,p.options.assisted?"Держите пробел":"Нажимайте пробел",22,shell,true,true);
                Bar(295,128,370,15,RGB(0xdd6751));Bar(606,128,59,15,seafoam);
                Bar(292+370*reel,121,6,29,shell);
                Label(293,151,372,31,$"Улов   {RoundToInt(50+50*Clamp01(reel/.84f))}%        {Max(0,4.5f-phaseAge):0.0} с",17,gold,false,true);
            }
        }
    }
}
