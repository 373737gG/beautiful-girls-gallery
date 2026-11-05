// 核对缩略图覆盖度
const fs = require('fs');
const html = fs.readFileSync('index.html', 'utf8');
const m = html.match(/const DEFAULT_DATA = \[([\s\S]*?)\n\];/);
const data = eval('[' + m[1] + ']');
let total = 0, missThumb = 0;
const missList = [];
for (const r of data) for (const p of (r.images || [])) {
  total++;
  if (p.startsWith('http') || p.startsWith('data:') || /\.gif$/i.test(p)) continue;
  const t = 'images/thumbs/' + p.replace(/\.[^.]+$/, '') + '.webp';
  if (!fs.existsSync(t)) { missThumb++; if (missList.length < 10) missList.push(p); }
}
console.log('引用总数', total, '缺缩略图:', missThumb);
if (missThumb) console.log(missList.join(' | '));
