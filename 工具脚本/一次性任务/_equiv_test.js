// 等效页面实测：真实执行 DEFAULT_DATA，验证 JS 运行时可消费 + race 分类集合 + 图片引用
const fs = require('fs');
const path = require('path');
const html = fs.readFileSync('index.html', 'utf8');
const start = html.indexOf('const DEFAULT_DATA = [');
assert(start > 0, 'DEFAULT_DATA 未找到');
// 括号配对 + 字符串状态扫描找配对 ]
let i = html.indexOf('[', start), depth = 0, inStr = false, q = '';
for (; i < html.length; i++) {
  const c = html[i];
  if (inStr) { if (c === '\\') { i++; continue; } if (c === q) inStr = false; continue; }
  if (c === '"' || c === "'") { inStr = true; q = c; continue; }
  if (c === '[') depth++;
  if (c === ']') { depth--; if (depth === 0) break; }
}
assert(depth === 0, '括号未配对');
const src = html.slice(start, i + 1) + ';\n';
const DATA = new Function(src + ' return DEFAULT_DATA;')();
console.log('rows:', DATA.length);
const races = {};
for (const r of DATA) {
  races[r.race] = (races[r.race] || 0) + 1;
  for (const f of ['id', 'name', 'source', 'type', 'race', 'desc', 'images', 'tags']) {
    if (!(f in r)) throw new Error('缺字段 ' + f + ' id' + r.id);
  }
  if (!Array.isArray(r.images) || !Array.isArray(r.tags)) throw new Error('images/tags 非数组 id' + r.id);
}
console.log('race 集合:', JSON.stringify(races));
// 魔法少女批抽查
const mg = DATA.filter(r => r.race === '魔法少女');
console.log('魔法少女人数:', mg.length, '| id 范围:', Math.min(...mg.map(r => r.id)), '-', Math.max(...mg.map(r => r.id)));
// 全库图片引用磁盘反查
let missing = [];
for (const r of DATA) for (const p of r.images) {
  if (!fs.existsSync(path.join('images', p))) missing.push(r.id + ':' + p);
}
console.log('图片引用总数:', DATA.reduce((s, r) => s + r.images.length, 0), '| 缺失:', missing.length);
// id 唯一性
const ids = DATA.map(r => r.id);
console.log('id 唯一:', new Set(ids).size === ids.length);
console.log('EQUIV_TEST_OK');
function assert(c, m) { if (!c) throw new Error(m); }
