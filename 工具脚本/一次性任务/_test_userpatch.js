// buildUserPatch/applyUserPatch 单测（从 index.html 拷贝的纯逻辑）
const fs = require('fs');
const html = fs.readFileSync('D:/zhumian/工作区/项目归档/美少女图鉴/index.html', 'utf8');
// 提取两个函数源码
function grab(name) {
  const m = html.match(new RegExp('function ' + name + '\\([\\s\\S]*?\\n}', ''));
  if (!m) throw new Error('not found: ' + name);
  return m[0];
}
const DEFAULT_DATA = [
  { id: 1, name: 'A', star: false, tags: ['x'], images: ['a.jpg'] },
  { id: 2, name: 'B', star: false, tags: [], images: [] },
  { id: 3, name: 'C', star: false, tags: [], images: [] },
];
eval(grab('buildUserPatch'));
eval(grab('applyUserPatch'));

let pass = 0, fail = 0;
function T(label, cond) { cond ? (pass++, console.log('PASS', label)) : (fail++, console.log('FAIL', label)); }

// 场景1：收藏 A + 改 B 的 desc → diff 正确
let cur = JSON.parse(JSON.stringify(DEFAULT_DATA));
cur[0].star = true; cur[1].desc = '新简介';
let up = buildUserPatch(cur);
T('收藏记入 diff', up.diff[1] && up.diff[1].star === true);
T('desc 改动记入 diff', up.diff[2] && up.diff[2].desc === '新简介');
T('无 del/add', up.del.length === 0 && up.add.length === 0);
// roundtrip：空 base 应用 patch
let base2 = JSON.parse(JSON.stringify(DEFAULT_DATA));
applyUserPatch(base2, JSON.parse(JSON.stringify(up)));
T('roundtrip 收藏还原', base2[0].star === true);
T('roundtrip desc 还原', base2[1].desc === '新简介');
T('roundtrip 未动的 C 无污染', base2[2].star === false && base2[2].desc === undefined);

// 场景2：删除角色 3
cur = JSON.parse(JSON.stringify(DEFAULT_DATA));
cur.splice(2, 1);
up = buildUserPatch(cur);
T('删除记入 del', up.del.includes(3));
base2 = JSON.parse(JSON.stringify(DEFAULT_DATA));
applyUserPatch(base2, JSON.parse(JSON.stringify(up)));
T('roundtrip 删除生效', base2.length === 2 && !base2.find(x => x.id === 3));

// 场景3：新增角色
cur = JSON.parse(JSON.stringify(DEFAULT_DATA));
cur.push({ id: 999, name: 'NEW', star: false });
up = buildUserPatch(cur);
T('新增记入 add', up.add.length === 1 && up.add[0].id === 999);
base2 = JSON.parse(JSON.stringify(DEFAULT_DATA));
applyUserPatch(base2, JSON.parse(JSON.stringify(up)));
T('roundtrip 新增生效', base2.length === 4 && base2[3].name === 'NEW');

// 场景4：旧全量迁移（模拟旧 dg_data：用户收藏了 B 改了 A 图）
let legacy = JSON.parse(JSON.stringify(DEFAULT_DATA));
legacy[1].star = true; legacy[0].images = ['new.jpg'];
up = buildUserPatch(legacy);
base2 = JSON.parse(JSON.stringify(DEFAULT_DATA));
applyUserPatch(base2, JSON.parse(JSON.stringify(up)));
T('迁移收藏不丢', base2[1].star === true);
T('迁移图改不丢', base2[0].images[0] === 'new.jpg');

// 场景5：v2 标记 + 空补丁
T('格式标记 v2', up.v === 2);
base2 = JSON.parse(JSON.stringify(DEFAULT_DATA));
applyUserPatch(base2, null);
T('null 补丁安全', base2.length === 3);

console.log(`\n${pass} pass, ${fail} fail`);
process.exit(fail ? 1 : 0);
