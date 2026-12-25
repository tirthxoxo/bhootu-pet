package com.tirthdarji.bhootu
import android.app.*;import android.content.Intent;import android.graphics.*;import android.os.*;import android.view.*;import android.widget.TextView
import kotlin.math.*
class OverlayService:Service(){
 private lateinit var wm:WindowManager;private lateinit var pet:TextView;private lateinit var bubble:TextView
 private val lines=listOf("Boo! Did I scare you?","Drink some water.","Take a small break.","You are doing great.","Focus mode on!","I am watching you work.","Time to stretch!","Stay hydrated, human.")
 private var li=0;private val handler=Handler(Looper.getMainLooper())
 override fun onBind(i:Intent?)=null
 override fun onCreate(){super.onCreate()
  val ch=NotificationChannel("bhootu","Bhootu",NotificationManager.IMPORTANCE_LOW);getSystemService(NotificationManager::class.java).createNotificationChannel(ch)
  startForeground(1,Notification.Builder(this,"bhootu").setContentTitle("Bhootu is floating").setContentText("Tap pet for lines").setSmallIcon(android.R.drawable.ic_dialog_info).build())
  wm=getSystemService(WINDOW_SERVICE) as WindowManager
  pet=TextView(this).apply{text="👻";textSize=64f;setShadowLayer(24f,0f,0f,Color.CYAN)}
  bubble=TextView(this).apply{text="Hi! I am Bhootu.";setBackgroundColor(Color.WHITE);setTextColor(Color.BLACK);setPadding(24,12,24,12);visibility=View.GONE}
  val type=WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
  val pp=WindowManager.LayoutParams(220,220,type,WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE,PixelFormat.TRANSLUCENT).apply{gravity=Gravity.TOP or Gravity.START;x=40;y=300}
  val bp=WindowManager.LayoutParams(520,WindowManager.LayoutParams.WRAP_CONTENT,type,WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE,PixelFormat.TRANSLUCENT).apply{gravity=Gravity.TOP or Gravity.START;x=40;y=180}
  wm.addView(bubble,bp);wm.addView(pet,pp)
  var dx=0;var dy=0;var sx=0f;var sy=0f;var moved=false
  pet.setOnTouchListener{v,e->when(e.action){
   MotionEvent.ACTION_DOWN->{dx=pp.x;dy=pp.y;sx=e.rawX;sy=e.rawY;moved=false;true}
   MotionEvent.ACTION_MOVE->{if(abs(e.rawX-sx)+abs(e.rawY-sy)>12)moved=true;pp.x=dx+(e.rawX-sx).toInt();pp.y=dy+(e.rawY-sy).toInt();bp.x=pp.x;bp.y=pp.y-120;wm.updateViewLayout(pet,pp);wm.updateViewLayout(bubble,bp);true}
   MotionEvent.ACTION_UP->{if(!moved){bubble.text=lines[li++%lines.size];bubble.visibility=View.VISIBLE;handler.removeCallbacksAndMessages(null);handler.postDelayed({bubble.visibility=View.GONE},3500)};true}
   else->false}}
  // gentle float animation
  var t=0.0;val tick=object:Runnable{override fun run(){t+=0.08;pet.translationY=(sin(t)*14).toFloat();handler.postDelayed(this,50)}};handler.post(tick)}
 override fun onDestroy(){handler.removeCallbacksAndMessages(null);if(::pet.isInitialized)wm.removeView(pet);if(::bubble.isInitialized)wm.removeView(bubble);super.onDestroy()}}
