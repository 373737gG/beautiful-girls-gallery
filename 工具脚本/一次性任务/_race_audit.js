// 全库 race 归属体检：①图片子目录与 race 一致性 ②type/desc 与 race 的语义矛盾候选
const fs = require('fs');
const html = fs.readFileSync('index.html', 'utf8');
const m = html.match(/const DEFAULT_DATA = \[([\s\S]*?)\n\];/);
const data = eval('[' + m[1] + ']');

console.log('总人数', data.length);

// ① 机械检查：图片子目录 ≠ race
console.log('\n== 图片子目录与 race 不一致 ==');
let n1 = 0;
for (const c of data) {
  for (const p of (c.images || [])) {
    if (p.startsWith('http') || p.startsWith('data:')) continue;
    const dir = p.split('/')[0];
    if (dir !== c.race) { n1++; console.log(`#${c.id} ${c.name} race=${c.race} type=${c.type} 图=${p}`); }
  }
}
if (!n1) console.log('（无）');

// ② 语义检查：type 含他类强关键词
const KW = {
  '龙族': ['龙娘', '龙角', '龙尾', '龙人'],
  '机娘': ['机械', '机器人', '仿生人', '人形终端', 'AI', '义体'],
  '吸血鬼': ['吸血鬼', '真祖'],
  '魔女': ['魔女', '魔法使'],
  '兽耳娘': ['兽耳', '狐娘', '猫娘', '猫耳', '狼人', '犬娘', '狐耳'],
  '精灵': ['精灵', '妖精'],
  '魔族': ['恶魔', '魅魔', '魔族'],
  '天使': ['天使', '堕天使', '炽天使'],
  '人族': ['人类'],
  '魔法少女': ['魔法少女'],
};
console.log('\n== type 与 race 矛盾候选（type 含他类关键词且不含本类关键词）==');
let n2 = 0;
for (const c of data) {
  const t = c.type || '';
  if (KW[c.race] && KW[c.race].some(k => t.includes(k))) continue;
  for (const [r, ks] of Object.entries(KW)) {
    if (r === c.race) continue;
    if (ks.some(k => t.includes(k))) {
      n2++;
      console.log(`#${c.id} ${c.name} race=${c.race} type=【${t}】 source=${c.source} 命中词=${ks.filter(k=>t.includes(k))}`);
      break;
    }
  }
}
if (!n2) console.log('（无）');

// ③ race 分布
const dist = {};
data.forEach(c => dist[c.race] = (dist[c.race] || 0) + 1);
console.log('\n== race 分布 ==', JSON.stringify(dist));
