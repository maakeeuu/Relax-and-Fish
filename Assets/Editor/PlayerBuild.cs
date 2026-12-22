using System;
using System.IO;
using System.Linq;
using System.Reflection;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;

class PixelImport : AssetPostprocessor
{
    void OnPreprocessTexture()
    {
        if(!assetPath.StartsWith("Assets/Resources/")) return;
        var t = (TextureImporter)assetImporter;
        t.mipmapEnabled = false;
        t.npotScale = TextureImporterNPOTScale.None;
        t.textureCompression = TextureImporterCompression.Uncompressed;
        t.filterMode = FilterMode.Point;
        t.wrapMode = TextureWrapMode.Clamp;
        t.isReadable = assetPath.Contains("Sprites/");
        t.sRGBTexture = true;
        t.alphaIsTransparency = false;
    }
}
public static class PlayerBuild
{
    public static void Setup()
    {
        PlayerSettings.companyName="WillowJetty";
        PlayerSettings.productName="Relax and Fish";
        PlayerSettings.bundleVersion="1.0.0";
        PlayerSettings.colorSpace=ColorSpace.Linear;
        PlayerSettings.fullScreenMode=FullScreenMode.Windowed;
        PlayerSettings.defaultScreenWidth=1280;
        PlayerSettings.defaultScreenHeight=720;
        PlayerSettings.resizableWindow=true;
        PlayerSettings.runInBackground=false;
        PlayerSettings.SplashScreen.show=false;
        PlayerSettings.SetUseDefaultGraphicsAPIs(BuildTarget.StandaloneWindows64,false);
        PlayerSettings.SetGraphicsAPIs(BuildTarget.StandaloneWindows64,new[]{GraphicsDeviceType.Direct3D12,GraphicsDeviceType.Direct3D11});
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Standalone, ScriptingImplementation.Mono2x);
        var hd = AssetDatabase.LoadAssetAtPath<HDRenderPipelineAsset>("Assets/Jetty.asset");
        if (!hd) {
            hd = ScriptableObject.CreateInstance<HDRenderPipelineAsset>();
            AssetDatabase.CreateAsset(hd,"Assets/Jetty.asset");
        }
        var s=hd.currentPlatformRenderPipelineSettings;
        s.supportCustomPass=true;
        s.supportShadowMask=s.supportSSR=s.supportSSAO=s.supportSSGI=s.supportSubsurfaceScattering=false;
        s.supportVolumetrics=s.supportVolumetricClouds=s.supportWater=s.supportDecals=s.supportDistortion=false;
        s.supportMotionVectors=false;
        s.supportedLitShaderMode=RenderPipelineSettings.SupportedLitShaderMode.ForwardOnly;
        hd.currentPlatformRenderPipelineSettings=s;
        EditorUtility.SetDirty(hd);
        GraphicsSettings.defaultRenderPipeline=hd;
        QualitySettings.renderPipeline=hd;
        var type=typeof(HDRenderPipelineAsset).Assembly.GetType("UnityEngine.Rendering.HighDefinition.HDRenderPipelineGlobalSettings");
        type.GetMethod("Ensure", BindingFlags.Static|BindingFlags.NonPublic).Invoke(null,new object[]{true});
        foreach(string png in Directory.GetFiles("Assets/Resources","*.png",SearchOption.AllDirectories)){
            var t=AssetImporter.GetAtPath(png.Replace('\\','/')) as TextureImporter;
            if(t!=null && (t.mipmapEnabled || t.npotScale!=TextureImporterNPOTScale.None))t.SaveAndReimport();
        }
        if(!File.Exists("Assets/Harbour.unity")){
            var scene=EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
            EditorSceneManager.SaveScene(scene,"Assets/Harbour.unity");
        }
        EditorBuildSettings.scenes=new[]{new EditorBuildSettingsScene("Assets/Harbour.unity",true)};
        AssetDatabase.SaveAssets();
    }
    public static void Preview()
    {
        Setup();
        var mat = new Material(Resources.Load<Shader>("Lagoon"));
        foreach(var layer in new[]{"sky","near","far","lit","reef"})mat.SetTexture("_"+layer,Resources.Load<Texture2D>("Land/"+layer+"0"));
        var hero=Resources.Load<Texture2D>("Sprites/hero");
        var actor=new Texture2D(480,270,TextureFormat.RGBA32,false){filterMode=FilterMode.Point};
        actor.SetPixels32(new Color32[480*270]);
        actor.SetPixels(215,102,40,40,hero.GetPixels(0,0,40,40));
        actor.Apply();
        mat.SetTexture("_cast",actor);
        mat.SetVector("_View",new Vector4(540,0,480,270));
        mat.SetVector("_Ocean",new Vector4(.09f,.47f,.54f,0));
        foreach(int hour in new[]{80,900}){
            mat.SetVector("_Cycle",new Vector4(hour,2,0,-1));
            var rt=RenderTexture.GetTemporary(480,270,0,RenderTextureFormat.ARGB32,RenderTextureReadWrite.sRGB);
            Graphics.Blit(null,rt,mat);
            RenderTexture.active=rt;
            var frame=new Texture2D(480,270,TextureFormat.RGB24,false);
            frame.ReadPixels(new Rect(0,0,480,270),0,0);
            var px=frame.GetPixels32();
            for(int y=0;y<135;y++)for(int x=0;x<480;x++){
                int i=y*480+x,j=(269-y)*480+x;
                (px[i],px[j])=(px[j],px[i]);
            }
            frame.SetPixels32(px);frame.Apply();
            File.WriteAllBytes("../../work/site"+hour+".png",frame.EncodeToPNG());
            RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);
        }
    }
    public static void Windows()
    {
        Setup();
        var path = Environment.GetCommandLineArgs().Contains("-checkPlayer") ? "../../work/Trial" : "../Windows";
        var report=BuildPipeline.BuildPlayer(new[]{"Assets/Harbour.unity"},Path.GetFullPath(path+"/Relax and Fish.exe"),BuildTarget.StandaloneWindows64,BuildOptions.CompressWithLz4);
        Debug.Log("PLAYER RESULT "+report.summary.result+" errors "+report.summary.totalErrors);
        if(report.summary.result!=BuildResult.Succeeded)EditorApplication.Exit(1);
    }
}
