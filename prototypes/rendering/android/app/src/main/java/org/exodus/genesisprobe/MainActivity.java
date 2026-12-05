package org.exodus.genesisprobe;

import android.app.Activity;
import android.content.res.Configuration;
import android.graphics.Color;
import android.os.*;
import android.view.*;
import android.widget.*;
import org.json.*;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.time.Instant;
import java.util.ArrayDeque;

/** Disposable standalone host: native render loop, event commands and 1 Hz diagnostics. */
public final class MainActivity extends Activity {
    private long handle;
    private boolean resumed, autoResetPending;
    private FrameLayout root;
    private Scene scene;
    private TextView status;
    private final Handler handler=new Handler(Looper.getMainLooper());
    private float yaw=.3f,pitch=.45f,distance=11f,renderScale=1f;
    private long peakPssBytes;
    private final ArrayDeque<JSONObject> systemSamples=new ArrayDeque<>();
    private JSONObject latest=new JSONObject();
    private String error="";
    private final Runnable poll=new Runnable(){public void run(){
        if(!resumed||handle==0)return;
        try{
            JSONObject value=new JSONObject(NativeBridge.stats(handle));
            long pssBytes=Debug.getPss()*1024L;peakPssBytes=Math.max(peakPssBytes,pssBytes);
            PowerManager power=(PowerManager)getSystemService(POWER_SERVICE);
            BatteryManager battery=(BatteryManager)getSystemService(BATTERY_SERVICE);
            JSONObject sample=new JSONObject();sample.put("elapsed_realtime_ms",SystemClock.elapsedRealtime());sample.put("pss_bytes",pssBytes);
            sample.put("thermal_status",Build.VERSION.SDK_INT>=29?power.getCurrentThermalStatus():JSONObject.NULL);
            sample.put("charging",battery.isCharging());sample.put("power_save_mode",power.isPowerSaveMode());
            if(systemSamples.size()==420)systemSamples.removeFirst();systemSamples.addLast(sample);
            value.put("system_samples",new JSONArray(systemSamples));value.put("memory_peak_sampled_pss_bytes",peakPssBytes);
            value.put("memory_source","android.os.Debug.getPss, sampled ~1Hz; not instantaneous peak RSS");
            value.put("device_model",Build.MANUFACTURER+" "+Build.MODEL);value.put("android_version",Build.VERSION.RELEASE);value.put("android_api",Build.VERSION.SDK_INT);
            value.put("hardware",Build.HARDWARE);value.put("is_emulator_hint",Build.HARDWARE.contains("ranchu")||Build.HARDWARE.contains("goldfish"));
            value.put("app_version","0.0.1-feasibility");value.put("build_type","debug APK; Rust release library");value.put("render_scale",renderScale);
            value.put("ambient_temperature_c",JSONObject.NULL);value.put("recorded_utc",Instant.now().toString());latest=value;
            JSONObject frames=value.optJSONObject("frames"),cadence=value.optJSONObject("cadence");
            String counts=frames==null?"":(" submitted "+frames.optLong("submitted_frames")+" / skipped "+frames.optLong("skipped_frames"));
            String fps=cadence==null?"Warmup / no measurement samples":String.format(java.util.Locale.US,"%.1f FPS, p95 %.1f ms",cadence.optDouble("median_fps"),cadence.optDouble("p95_frame_ms"));
            status.setText("Genesis • native Vulkan • illustrative scene\n"+value.optString("status")+counts+"\n"+fps+" • PSS "+(pssBytes/1048576)+" MiB\n"+error);
            if(autoResetPending&&frames!=null&&frames.optLong("submitted_frames")>0){autoResetPending=false;reset();}
        }catch(Exception e){showError(e);}
        handler.postDelayed(this,1000);
    }};
    @Override public void onCreate(Bundle saved){
        super.onCreate(saved);getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);autoResetPending=getIntent().getBooleanExtra("auto_reset",false);handle=NativeBridge.start();root=new FrameLayout(this);setContentView(root);
        LinearLayout panel=new LinearLayout(this);panel.setOrientation(LinearLayout.VERTICAL);panel.setPadding(12,32,12,12);panel.setBackgroundColor(0xDD071321);
        status=new TextView(this);status.setTextColor(Color.WHITE);status.setText("Starting Genesis feasibility");status.setTextSize(12);status.setLines(6);panel.addView(status);
        LinearLayout first=new LinearLayout(this);panel.addView(first);Spinner quality=spinner(new String[]{"Low mesh","Medium mesh","High mesh"});quality.setContentDescription("Quality");first.addView(quality);quality.setSelection(1);
        quality.setOnItemSelectedListener(new AdapterView.OnItemSelectedListener(){public void onNothingSelected(AdapterView<?> p){}public void onItemSelected(AdapterView<?> p,View v,int position,long id){if(handle!=0)try{NativeBridge.quality(handle,position);}catch(Exception e){showError(e);}}});
        button(first,"Reset",MainActivity.this::reset);button(first,"Save JSON",this::save);
        LinearLayout second=new LinearLayout(this);panel.addView(second);Spinner scale=spinner(new String[]{"100% pixels","75% pixels","50% pixels"});scale.setContentDescription("Render scale");second.addView(scale);
        scale.setOnItemSelectedListener(new AdapterView.OnItemSelectedListener(){public void onNothingSelected(AdapterView<?> p){}public void onItemSelected(AdapterView<?> p,View v,int position,long id){renderScale=new float[]{1f,.75f,.5f}[position];applyScale();}});
        button(second,"Recreate",this::recreateSurface);LinearLayout third=new LinearLayout(this);panel.addView(third);
        button(third,"Zero-size",()->{if(scene==null)return;Scene captured=scene;try{NativeBridge.resize(handle,0,0);handler.postDelayed(()->{if(handle!=0&&scene==captured&&captured.getHolder().getSurface().isValid()){try{NativeBridge.resize(handle,captured.getHolder().getSurfaceFrame().width(),captured.getHolder().getSurfaceFrame().height());}catch(Exception e){showError(e);}}},750);}catch(Exception e){showError(e);}});
        button(third,"Device loss",()->{try{NativeBridge.lose(handle);}catch(Exception e){showError(e);}});
        button(third,"Copy JSON",()->{try{android.content.ClipboardManager clipboard=(android.content.ClipboardManager)getSystemService(CLIPBOARD_SERVICE);clipboard.setPrimaryClip(android.content.ClipData.newPlainText("Genesis feasibility metrics",latest.toString(2)));error="Metrics copied to clipboard";}catch(Exception e){showError(e);}});
        root.addView(panel,new FrameLayout.LayoutParams(-1,-2,Gravity.TOP));root.setOnApplyWindowInsetsListener((view,insets)->{panel.setPadding(12,Math.max(12,insets.getSystemWindowInsetTop()),12,12);return insets;});recreateSurface();
    }
    private Spinner spinner(String[] values){Spinner s=new Spinner(this);s.setAdapter(new ArrayAdapter<>(this,android.R.layout.simple_spinner_dropdown_item,values));return s;}
    private void button(LinearLayout row,String label,Runnable action){Button b=new Button(this);b.setText(label);b.setTextSize(11);b.setContentDescription(label);row.addView(b,new LinearLayout.LayoutParams(-2,-2));b.setOnClickListener(v->action.run());}
    private void showError(Exception e){error="FAIL: "+e.getMessage();if(status!=null)status.setText(error);}
    private void reset(){try{NativeBridge.reset(handle);peakPssBytes=0;systemSamples.clear();error="";}catch(Exception e){showError(e);}}
    private void save(){try{latest.put("run_id","android-"+Instant.now().toString());try(FileOutputStream stream=new FileOutputStream(new File(getFilesDir(),"last-run.json"))){stream.write(latest.toString(2).getBytes(StandardCharsets.UTF_8));}error="Saved private files/last-run.json";}catch(Exception e){showError(e);}}
    private void recreateSurface(){try{Scene old=scene;scene=null;if(handle!=0)NativeBridge.detach(handle);if(old!=null)root.removeView(old);scene=new Scene();root.addView(scene,0,new FrameLayout.LayoutParams(-1,-1));scene.post(this::applyScale);}catch(Exception e){showError(e);}}
    private void applyScale(){if(scene!=null&&scene.getWidth()>0&&scene.getHeight()>0)scene.getHolder().setFixedSize(Math.max(1,Math.round(scene.getWidth()*renderScale)),Math.max(1,Math.round(scene.getHeight()*renderScale)));}
    @Override public void onConfigurationChanged(Configuration c){super.onConfigurationChanged(c);if(scene!=null)scene.post(this::applyScale);}
    @Override public void onResume(){super.onResume();resumed=true;try{if(handle!=0)NativeBridge.pause(handle,false);}catch(Exception e){showError(e);}handler.removeCallbacks(poll);handler.post(poll);}
    @Override public void onPause(){resumed=false;handler.removeCallbacksAndMessages(null);try{if(handle!=0)NativeBridge.pause(handle,true);}catch(Exception e){showError(e);}super.onPause();}
    @Override public void onDestroy(){resumed=false;handler.removeCallbacksAndMessages(null);long old=handle;handle=0;try{if(old!=0)NativeBridge.stop(old);}catch(Exception e){showError(e);}super.onDestroy();}
    private final class Scene extends SurfaceView implements SurfaceHolder.Callback {
        private float previousX,previousY;private final ScaleGestureDetector pinch;
        Scene(){super(MainActivity.this);getHolder().addCallback(this);setContentDescription("Genesis Vulkan scene");pinch=new ScaleGestureDetector(MainActivity.this,new ScaleGestureDetector.SimpleOnScaleGestureListener(){@Override public boolean onScale(ScaleGestureDetector d){distance=Math.max(7f,Math.min(24f,distance/d.getScaleFactor()));sendCamera();return true;}});}
        public void surfaceCreated(SurfaceHolder holder){if(scene!=this||handle==0)return;try{NativeBridge.attach(handle,holder.getSurface(),holder.getSurfaceFrame().width(),holder.getSurfaceFrame().height());NativeBridge.pause(handle,!resumed);}catch(Exception e){showError(e);}}
        public void surfaceChanged(SurfaceHolder holder,int format,int w,int h){if(scene!=this||handle==0)return;try{NativeBridge.resize(handle,w,h);}catch(Exception e){showError(e);}}
        public void surfaceDestroyed(SurfaceHolder holder){if(scene!=this||handle==0)return;try{NativeBridge.detach(handle);}catch(Exception e){showError(e);}}
        private void sendCamera(){if(handle!=0&&scene==this)try{NativeBridge.camera(handle,yaw,pitch,distance);}catch(Exception e){showError(e);}}
        @Override public boolean onTouchEvent(MotionEvent event){pinch.onTouchEvent(event);if(event.getActionMasked()==MotionEvent.ACTION_DOWN){previousX=event.getX();previousY=event.getY();}else if(event.getActionMasked()==MotionEvent.ACTION_MOVE&&event.getPointerCount()==1){yaw+=(event.getX()-previousX)*.005f;pitch=Math.max(-1.4f,Math.min(1.4f,pitch+(event.getY()-previousY)*.005f));previousX=event.getX();previousY=event.getY();sendCamera();}else if(event.getActionMasked()==MotionEvent.ACTION_UP)performClick();return true;}
        @Override public boolean performClick(){super.performClick();return true;}
    }
}
