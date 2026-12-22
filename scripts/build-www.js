// Copia solo lo que el juego necesita a www/ (lo que empaqueta la app).
const fs=require('fs'),path=require('path');
const root=path.join(__dirname,'..'),out=path.join(root,'www');
const keep=['index.html','manifest.webmanifest','sw.js','ads.js','assets','fonts','garra','asalto'];
fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out);
const skip=f=>/\.bak$/.test(f);
function cp(a,b){const s=fs.statSync(a);if(s.isDirectory()){fs.mkdirSync(b,{recursive:true});for(const f of fs.readdirSync(a))cp(path.join(a,f),path.join(b,f))}else if(!skip(a))fs.copyFileSync(a,b)}
for(const k of keep)cp(path.join(root,k),path.join(out,k));
console.log('www listo');
