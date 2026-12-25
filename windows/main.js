const {app,BrowserWindow}=require('electron');
app.whenReady().then(()=>{const w=new BrowserWindow({width:320,height:380,transparent:true,frame:false,alwaysOnTop:true,resizable:false,skipTaskbar:true,webPreferences:{nodeIntegration:false}});w.loadURL('https://tirthxoxo.github.io/bhootu/?widget=1');w.setAlwaysOnTop(true,'screen-saver');});
