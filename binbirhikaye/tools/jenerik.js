// Jenerik yazıları (saydam PNG). Kullanım: node jenerik.js
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const A=path.resolve(__dirname,'../assets'),f=n=>'data:font/woff2;base64,'+fs.readFileSync(A+'/fonts/'+n).toString('base64');
const css=`@font-face{font-family:M;src:url(${f('montserrat-latin-900-normal.woff2')});unicode-range:U+0000-00FF,U+0131,U+2000-206F}
@font-face{font-family:M;src:url(${f('montserrat-latin-ext-900-normal.woff2')});unicode-range:U+0100-02AF,U+1E00-1EFF}
body{margin:0;width:1920px;height:1080px;font-family:M;font-weight:900}.k{position:absolute;left:110px;top:270px}
.b{color:#f2c057;font-size:190px;line-height:.98;letter-spacing:-3px;text-shadow:0 0 45px #d9a44188,0 9px 0 #5a3a0c,0 15px 45px #000}
.s{color:#fff;font-size:58px;margin-top:40px;text-shadow:0 6px 20px #000,0 0 6px #000}.r{display:inline-block;background:#b3262d;color:#fff;font-size:76px;padding:16px 44px;margin-top:44px;box-shadow:0 9px 30px #000a}`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});
for(const [n,h] of [['acilis','<div class=b>BİNBİR<br>HİKAYE</div><div class=s>Efsaneler · Tarih · Gizem</div>'],['kapanis','<div class=b>BİNBİR<br>HİKAYE</div><div class=r>ABONE OLUN</div><div class=s>Yeni hikâyeleri kaçırmayın</div>']]){
await p.setContent(`<style>${css}</style><div class=k>${h}</div>`);await p.waitForTimeout(300);await p.screenshot({path:`${A}/jenerik/${n}.png`,omitBackground:true})}await b.close()})();
