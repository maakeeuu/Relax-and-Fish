using UnityEngine;
using UnityEngine.Rendering;
namespace Relax
{
    sealed partial class Jetty
    {
        RayTracingAccelerationStructure shoal;
        Mesh occluder;
        RenderTexture rays;
        ComputeShader sun;
        int sunKernel;
        bool rayFault;
        bool CanTrace=>!rayFault&&SystemInfo.supportsInlineRayTracing;
        void MakeRayScene(){
            sun=Resources.Load<ComputeShader>("SunShafts");
            sunKernel=sun.FindKernel("TraceSun");
            if(!sun.IsSupported(sunKernel))throw new System.NotSupportedException("TraceSun");
            rays=new RenderTexture(480,270,0,RenderTextureFormat.RFloat){enableRandomWrite=true,filterMode=FilterMode.Point};
            rays.Create();
            occluder=new Mesh{name="Fish shadow volume"};
            occluder.vertices=new[]{
                new Vector3(-12,0,0),new Vector3(0,0,-5),new Vector3(13,0,0),new Vector3(0,0,5),
                new Vector3(0,-6,0),new Vector3(0,6,0),
                new Vector3(-16,-5,0),new Vector3(-16,5,0),new Vector3(-16,0,2),
                new Vector3(-16,0,-2),new Vector3(-8,0,0)
            };
            occluder.triangles=new[]{0,1,4,1,2,4,2,3,4,3,0,4,0,5,1,1,5,2,2,5,3,3,5,0,
                6,8,10,8,7,10,7,9,10,9,6,10,6,9,7,6,7,8};
            occluder.RecalculateBounds();
            shoal=new RayTracingAccelerationStructure();
        }
        bool LightPass(){
            if(!wet||!p.options.rays||!CanTrace)return false;
            try{
                if(shoal==null)MakeRayScene();
                shoal.ClearInstances();
                var cfg=new RayTracingMeshInstanceConfig(occluder,0,sea){enableTriangleCulling=false};
                int n=0;
                foreach(var s in school){
                    if(!s.loot.IsFish||s.taken)continue;
                    float h=SwimY(s)-top;
                    if(h< -180||h>290)continue;
                    var m=Matrix4x4.TRS(new Vector3(s.x,h,0),Quaternion.identity,
                        new Vector3(s.pace<0?-1:1,1,1)*s.scale);
                    shoal.AddInstance(cfg,m);
                    n++;
                }
                if(n==0)return false;
                shoal.Build();
                sun.SetFloat("_Wave",anim);
                sun.SetInt("_Samples",p.options.experimental?15:5);
                sun.SetRayTracingAccelerationStructure(sunKernel,"_Shoal",shoal);
                sun.SetTexture(sunKernel,"_Light",rays);
                sun.Dispatch(sunKernel,60,34,1);
                sea.SetTexture("_rays",rays);
                return true;
            }catch(System.Exception ex){
                Debug.LogWarning("DXR unavailable: "+ex);
                rayFault=true;p.options.rays=false;
                Say("Включены обычные лучи. Трассировка недоступна.");
                return false;
            }
        }
        void OnDestroy(){
            shoal?.Release();
            if(rays)rays.Release();
            if(occluder)Destroy(occluder);
            if(canvas)Destroy(canvas);
            if(sea)Destroy(sea);
            foreach(var painted in portraits.Values)if(painted)Destroy(painted);
        }
    }
}
