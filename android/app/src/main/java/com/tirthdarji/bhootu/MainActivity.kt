package com.tirthdarji.bhootu
import android.app.Activity;import android.content.Intent;import android.net.Uri;import android.os.Bundle;import android.provider.Settings;import android.widget.Button;import android.widget.LinearLayout;import android.widget.TextView
class MainActivity:Activity(){
 override fun onCreate(b:Bundle?){super.onCreate(b)
  val root=LinearLayout(this).apply{orientation=LinearLayout.VERTICAL;setPadding(48,48,48,48)}
  root.addView(TextView(this).apply{text="Bhootu by Tirth Darji";textSize=26f})
  root.addView(TextView(this).apply{text="1. Allow Display over other apps\n2. Tap Start Bhootu\n3. Bhootu floats over every app. Drag to move, tap for lines."})
  root.addView(Button(this).apply{text="Allow overlay permission";setOnClickListener{startActivity(Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION,Uri.parse("package:$packageName")))}})
  root.addView(Button(this).apply{text="Start Bhootu";setOnClickListener{if(Settings.canDrawOverlays(this@MainActivity))startForegroundService(Intent(this@MainActivity,OverlayService::class.java))}})
  root.addView(Button(this).apply{text="Stop Bhootu";setOnClickListener{stopService(Intent(this@MainActivity,OverlayService::class.java))}})
  setContentView(root)}}
