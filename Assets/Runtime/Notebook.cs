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
        static readonly string[] titles={"","Переезд","Мутации","Стол чар","Удочки","Приманки","Торговец","Сумка","Атлас рыб","Награды","Настройки","Новый круг","Подсказки","Прилавок","Снасти"};
        static readonly Color32 ink=RGB(0x1b2c37),pine=RGB(0x164047),deep=RGB(0x10232e),paper=RGB(0xffedcc),shell=RGB(0xfff8e1),gold=RGB(0xffd079),seafoam=RGB(0x91f1cb),rust=RGB(0x783c28);
        Page page;
        struct Target {public Rect r;public string text; public Action click;}
        readonly List<Target> buttons=new List<Target>();
        readonly List<Catch> recent=new List<Catch>();
        bool handCursor;
        int selected, focus=-1, down=-1, first,atlasWorld, sheetPage;
        const int Rows=6;
        Font titleFont,bodyFont;
        Texture2D brass,keycap,pressed,ivory,dial,winder,trim,bookArt;
        Sheet ticks;
        GUIStyle style;
        float unit,ox,oy;
        Rect Box(float x,float y,float w,float h){
            float left=Round(ox+x*unit),upper=Round(oy+y*unit);
            return new Rect(left,upper,Round(ox+(x+w)*unit)-left,Round(oy+(y+h)*unit)-upper);
        }
        Vector2 Mouse=>new Vector2(Input.mousePosition.x,Screen.height-Input.mousePosition.y);
        void Bar(float x,float y,float w,float h,Color c){
            if(w<=0||h<=0)return;
            GUI.color=c;GUI.DrawTexture(Box(x,y,w,h),Texture2D.whiteTexture);GUI.color=Color.white;
        }
        void Frame(float x,float y,float w,float h,Texture2D texture=null,float edge=13){
            if(!texture)texture=brass;
            float b=Min(edge,Min(w*.44f,h*.44f));
            for(int j=0;j<3;j++)
            for(int i=0;i<3;i++){
                float sx=i==0?0:i==1?8:40,sy=j==0?24:j==1?8:0;
                float px=i==0?x:i==1?x+b:x+w-b,py=j==0?y:j==1?y+b:y+h-b;
                GUI.DrawTextureWithTexCoords(Box(px,py,i==1?w-b*2:b,j==1?h-b*2:b),texture,new Rect(sx/48,sy/32,(i==1?32:8)/48f,(j==1?16:8)/32f));
            }
        }
        void Label(float x,float y,float w,float h,string text,int size,Color color,bool title=false,bool mid=false,bool wrap=false){
            if(string.IsNullOrEmpty(text))return;
            style.font=title?titleFont:bodyFont;
            style.normal.textColor=color.gamma;
            style.wordWrap=wrap;
            style.alignment=mid?TextAnchor.MiddleCenter:TextAnchor.MiddleLeft;
            Rect r=Box(x,y,w,h);
            var gc=new GUIContent(text);
            style.fontSize=RoundToInt(size*unit*(p.options.large&&!title?1.12f:1));
            while(style.fontSize>10*unit && (wrap?style.CalcHeight(gc,r.width)>r.height:style.CalcSize(gc).x>r.width))style.fontSize--;
            GUI.Label(r,gc,style);
        }
        void Pic(Sheet sheet,int col,int row,float x,float y,float w,float h){
            GUI.DrawTextureWithTexCoords(Box(x,y,w,h),sheet.t,new Rect(col*sheet.w/(float)sheet.stride,1-(row+1)*sheet.h/(float)sheet.rows,sheet.w/(float)sheet.stride,sheet.h/(float)sheet.rows));
        }
        void Icon(int id,float x,float y,float size=28)=>Pic(icons,id,0,x,y,size,size);
        int Hit(float x,float y,float w,float h,string text,Action click){
            if(click==null)return -1;
            var r=Box(x,y,w,h);
            int i=buttons.Count;
            buttons.Add(new Target{r=r,text=text,click=click});
            return i;
        }
        bool Pointed(int i)=>i>=0&&(focus==i||buttons[i].r.Contains(Mouse));
        void Button(float x,float y,float w,float h,string s,Action click,bool key=false,int icon=-1,int tab=-1){
            int i=Hit(x,y,w,h,s,click);
            bool enabled=i>=0,pointed=Pointed(i),press=enabled&&i==down;
            float yy=y+(press?2:0);
            bool light=pointed||key;
            Frame(x,yy,w,h,!enabled?ivory:press||key?pressed:pointed?ivory:keycap,10);
            if(pointed){
                Bar(x+11,yy+h-7,w-22,2,rust);
                Bar(x+9,yy+h-9,3,3,rust);Bar(x+w-12,yy+h-9,3,3,rust);
            }
            int off=icon>=0||tab>=0?27:0;
            if(icon>=0)Icon(icon,x+10,yy+h*.5f-12,24);
            if(tab>=0)Pic(ticks,tab,0,x+9,yy+h*.5f-12,24,24);
            Label(x+10+off,yy,w-20-off,h,s,16,!enabled?rust:light?(Color)ink:shell,false,true);
        }
        void Open(Page next){
            exitAnyway=false;
            page=next;selected=first=sheetPage=0;focus=down=-1;buttons.Clear();atlasWorld=p.world;
            if(next==Page.Rods||next==Page.Gear||next==Page.Enchant)Select(p.rod);
            if(next==Page.Travel)Select(p.world);
            if(next==Page.Market||next==Page.Mutation)Select(FeaturedIndex());
            if(next!=Page.None){landingUntil=0;noticeTime=0;}
            Sound(6);
        }
        void Act(string s){focus=down=-1;Say(s);Sound(6);Save();}
        void Select(int id){selected=id;first=selected/Rows*Rows;}
        void HandleMenu(){
            if(Input.GetKeyDown(KeyCode.Escape)){
                if(page==Page.None)Open(Page.Settings);
                else {Save();Open(Page.None);}
                return;
            }
            bool hud=page==Page.None;
            if(hud&&phase==Phase.Walk){
                if(Input.GetKeyDown(KeyCode.I))Open(Page.Bag);
                if(Input.GetKeyDown(KeyCode.J))Open(Page.Diary);
                if(Input.GetKeyDown(KeyCode.H))Open(Page.Guide);
                if(Input.GetKeyDown(KeyCode.C))OpenCreel();
                if(Input.GetKeyDown(KeyCode.LeftArrow)||Input.GetKeyDown(KeyCode.RightArrow)||Input.GetKeyDown(KeyCode.Space))focus=-1;
            }
            int n=buttons.Count;
            if(n==0){focus=down=-1;return;}
            if(Input.GetKeyDown(KeyCode.Tab)||!hud&&(Input.GetKeyDown(KeyCode.DownArrow)||Input.GetKeyDown(KeyCode.UpArrow)||Input.GetKeyDown(KeyCode.RightArrow)||Input.GetKeyDown(KeyCode.LeftArrow))){
                int d=Input.GetKey(KeyCode.LeftShift)||Input.GetKey(KeyCode.RightShift)||Input.GetKeyDown(KeyCode.UpArrow)||Input.GetKeyDown(KeyCode.LeftArrow)?-1:1;
                focus=(focus<0?(d==1?0:n-1):(focus+n+d)%n);
            }
            if(focus>=n)focus=-1;
            if((Input.GetKeyDown(KeyCode.Return)||!hud&&Input.GetKeyDown(KeyCode.Space))&&focus>=0){
                buttons[focus].click();return;
            }
            if(Input.GetMouseButtonDown(0))down=buttons.FindIndex(b=>b.r.Contains(Mouse));
            if(Input.GetMouseButtonUp(0)){
                int i=down;down=-1;focus=-1;
                if(i>=0&&i<n&&buttons[i].r.Contains(Mouse))buttons[i].click();
            }
        }
        string TimeText(float seconds)=>$"{(int)seconds/60:00}:{(int)seconds%60:00}";
        void LoadDesk(){
            titleFont=Resources.Load<Font>("Pixel");bodyFont=Resources.Load<Font>("Text");
            style=new GUIStyle{clipping=TextClipping.Clip};
            Texture2D Art(string key)=>Resources.Load<Texture2D>("Sprites/"+key);
            brass=Art("brass");keycap=Art("key");pressed=Art("pressed");ivory=Art("ivory");
            dial=Art("dial");winder=Art("reel");trim=Art("trim");bookArt=Art("book");
            ticks=new Sheet("ticks",20,20);
        }
        void OnGUI(){
            if(Event.current.type!=EventType.Repaint||game==null)return;
            if(style==null)LoadDesk();
            unit=Min(Screen.width/960f,Screen.height/540f);ox=(Screen.width-960*unit)*.5f;oy=(Screen.height-540*unit)*.5f;
            buttons.Clear();
            if(page==Page.None)Hud();else BookView();
            bool hand=buttons.Exists(b=>b.r.Contains(Mouse));
            if(handCursor!=hand){
                handCursor=hand;
                Cursor.SetCursor(hand?pointer:null,hand?Vector2.one:Vector2.zero,CursorMode.Auto);
            }
            if(noticeTime>0 && notice.Length>0){
                int y=page==Page.None?70:491;
                int width=Clamp(48+notice.Length*9,205,890);
                Frame(480-width/2,y,width,38);
                Label(494-width/2,y,width-28,38,notice,16,gold,false,true);
            }
            if(journal.readOnly){Bar(0,0,960,20,rust);Label(0,0,960,20,journal.notice,14,shell,false,true);}
        }
    }
}
