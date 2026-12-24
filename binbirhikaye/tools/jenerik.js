// Kanal jeneriğini kare kare çizer. Kullanım: node jenerik.js <süre> <çıktı.mp4> [kapanis] | node jenerik.js kare <sn> <çıktı.png> [kapanis]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const F=path.resolve(__dirname,'../assets/fonts'),b=n=>'data:font/woff2;base64,'+fs.readFileSync(F+'/'+n).toString('base64');
const ff=(n,f)=>`@font-face{font-family:${n};src:url(${b(f+'.woff2')});unicode-range:U+0000-00FF}@font-face{font-family:${n};src:url(${b(f.replace('latin','latin-ext')+'.woff2')});unicode-range:U+0100-02AF}`;
(async()=>{const A=process.argv.slice(2),br=await chromium.launch(),p=await br.newPage({viewport:{width:1920,height:1080}});
await p.setContent(fs.readFileSync(__dirname+'/jenerik.html','utf8').replace('/*FONT*/',ff('CZ','cinzel-latin-600-normal')+ff('CD','cinzel-decorative-latin-700-normal')));
await p.evaluate(()=>Promise.all(['CZ','CD'].map(f=>document.fonts.load('50px '+f,'BİNBİR HİKAYE'))));
const al=(t,D,k)=>p.evaluate(([t,D,k])=>{kare(t,D,k);return c.toDataURL('image/jpeg',.95)},[t,D,k]).then(u=>Buffer.from(u.split(',')[1],'base64'));
if(A[0]=='kare')fs.writeFileSync(A[2],await al(+A[1],6.5,A[3]=='kapanis'));
else{const D=+A[0],v=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709',A[1]],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<Math.round(D*30);i++)if(!v.stdin.write(await al(i/30,D,A[2]=='kapanis')))await new Promise(r=>v.stdin.once('drain',r));
v.stdin.end();await new Promise(r=>v.on('close',r))}await br.close()})();
