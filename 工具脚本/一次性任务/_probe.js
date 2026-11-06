const fs=require('fs');
const h=fs.readFileSync('index.html','utf8');
const m=h.match(/const DEFAULT_DATA = \[([\s\S]*?)\n\];/);
const d=eval('['+m[1]+']');
console.log('== 马娘相关 ==');
for(const c of d) if(/马娘|ウマ娘|赛马娘/i.test(c.name+c.source+(c.tags||[]).join(''))) console.log('#'+c.id,c.name,'| race='+c.race,'| type='+c.type);
console.log('== 兽耳娘 type 分布 ==');
const t={};
for(const c of d) if(c.race==='兽耳娘') t[c.type]=(t[c.type]||0)+1;
console.log(JSON.stringify(t));
console.log('== 各 race 的 type 分布(仅列 >=3 人的) ==');
const rt={};
for(const c of d){ (rt[c.race]=rt[c.race]||{})[c.type]=(rt[c.race][c.type]||0)+1; }
for(const r in rt){ const arr=Object.entries(rt[r]).filter(([k,v])=>v>=3).sort((a,b)=>b[1]-a[1]); if(arr.length) console.log(r+': '+arr.map(([k,v])=>k+'('+v+')').join('、')); }
console.log('== type 含魔法少女但 race 不是魔法少女的 ==');
for(const c of d) if(/魔法少女/.test(c.type)&&c.race!=='魔法少女') console.log('#'+c.id,c.name,'| race='+c.race,'| type='+c.type,'|',c.source);
console.log('== 最近上传文件的缩略图覆盖 ==');
const dirs=['机娘'];
for(const dir of dirs){
  const files=fs.readdirSync('images/'+dir).filter(f=>/2026110[67]/.test(f));
  for(const f of files){
    const th='images/thumbs/'+dir+'/'+f.replace(/\.[^.]+$/,'')+'.webp';
    console.log(dir+'/'+f, 'thumb:', fs.existsSync(th));
  }
}
