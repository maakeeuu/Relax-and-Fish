using System;
using System.IO;
using System.Text;
using System.Security.Cryptography;
using UnityEngine;

namespace Relax
{
    [Serializable]
    public sealed class Options
    {
        public int size=1, fps=2, volume=6;
        public bool fullscreen, rays, experimental, quiet, assisted, contrast, guide=true, large;
        public static readonly int[] Width={960,1280,1600,1920,2560,3840};
        public static readonly int[] Limit={30,45,60,90,120,144,240,-1};
        public void Apply(bool resolution)
        {
            fps=Mathf.Clamp(fps,0,Limit.Length-1);
            size=Mathf.Clamp(size,0,Width.Length-1);
            QualitySettings.vSyncCount=0;
            Application.targetFrameRate=Limit[fps];
            AudioListener.volume=Mathf.Clamp01(volume*.1f);
            if(resolution) Screen.SetResolution(Width[size],Width[size]*9/16,fullscreen?FullScreenMode.FullScreenWindow:FullScreenMode.Windowed);
        }
    }

    public partial class Profile
    {
        public float playerX=779;
        public Options options=new Options();
        [SerializeField] internal CastSnapshot pending;
    }

    public sealed class Journal
    {
        [Serializable] sealed class Record { public int version; public string data, check; }
        const int Version=2;
        public string notice="";
        public bool readOnly;
        readonly string file;
        public Journal(string folder){ file=Path.Combine(folder,"harbour.json"); }
        static string Check(string s)
        {
            using(var h=SHA256.Create()) return Convert.ToBase64String(h.ComputeHash(Encoding.UTF8.GetBytes(s)));
        }
        public Profile Read()
        {
            bool damaged=false;
            foreach(string path in new[]{file,file+".tmp",file+".bak",file+".old"})
            {
                if(!File.Exists(path))continue;
                try{
                    var r=JsonUtility.FromJson<Record>(File.ReadAllText(path));
                    if(r.version>Version) {
                        readOnly=true;
                        notice="Сохранение из новой версии. Запись отключена.";
                        return new Profile();
                    }
                    if(r.version<1||Check(r.data)!=r.check)throw new InvalidDataException();
                    var p=new Profile();
                    JsonUtility.FromJsonOverwrite(r.data,p);
                    if(r.version==1)p.pending=default;
                    if(!p.pending.Valid())throw new InvalidDataException("Invalid fishing checkpoint");
                    p.playerX=Mathf.Clamp(p.playerX,38,966);
                    if(p.options==null)p.options=new Options();
                    if(path!=file){
                        notice="Дневник восстановлен из резервной копии.";
                        if(File.Exists(file)) File.Move(file,file+".broken."+DateTime.UtcNow.Ticks);
                    }
                    return p;
                }catch(Exception e){damaged=true;Debug.LogWarning("Journal: "+e.Message);}
            }
            if(damaged){notice="Не удалось прочитать дневник. Старые файлы сохранены.";readOnly=true;}
            return new Profile();
        }
        public bool Write(Profile p)
        {
            if(readOnly)return false;
            try {
                Directory.CreateDirectory(Path.GetDirectoryName(file));
                var json=JsonUtility.ToJson(p);
                var r=new Record{version=Version,data=json,check=Check(json)};
                var bytes=Encoding.UTF8.GetBytes(JsonUtility.ToJson(r));
                using(var f=new FileStream(file+".tmp",FileMode.Create,FileAccess.Write,FileShare.None)){
                    f.Write(bytes,0,bytes.Length);
                    f.Flush(true);
                }
                if(File.Exists(file)){
                    if(File.Exists(file+".bak"))File.Copy(file+".bak",file+".old",true);
                    File.Replace(file+".tmp",file,file+".bak");
                }else File.Move(file+".tmp",file);
                return true;
            }catch(Exception e){Debug.LogWarning("Journal: "+e.Message);notice="Запись не удалась. Проверьте место на диске.";return false;}
        }
    }
}
