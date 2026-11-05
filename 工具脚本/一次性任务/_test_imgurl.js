// 验证双前缀修复：复刻页面调用链 thumbURL(resolveImg(raw)) / resolveImg(resolveImg(raw))
const fs = require('fs');
const html = fs.readFileSync('index.html', 'utf8');

function extractFn(name){
  const m = html.match(new RegExp('function ' + name + '\\(p\\)\\{[\\s\\S]*?\\n\\}'));
  if(!m) throw new Error('找不到 ' + name);
  return m[0];
}
const resolveImg = eval('(' + extractFn('resolveImg') + ')');
const thumbURL = eval('(' + extractFn('thumbURL') + ')');

let fail = 0;
function expect(label, got, want){
  const ok = got === want;
  if(!ok){ fail++; console.log('FAIL', label, '=>', got, '期望', want); }
  else console.log('ok  ', label, '=>', got);
}

// 核心场景：卡片渲染传的是已解析路径（昨晚 bug 根源）
const raw = '龙族/02_1.jpg';
expect('卡片缩略图 thumbURL(resolveImg(raw))', thumbURL(resolveImg(raw)), 'images/thumbs/龙族/02_1.webp');
expect('卡片原图 data-full resolveImg(resolveImg(raw))', resolveImg(resolveImg(raw)), 'images/龙族/02_1.jpg');
// 直接传裸路径（thumbURL 原设计）也要对
expect('裸路径 thumbURL', thumbURL(raw), 'images/thumbs/龙族/02_1.webp');
expect('裸路径 resolveImg', resolveImg(raw), 'images/龙族/02_1.jpg');
// 三重调用也不炸（幂等）
expect('幂等三连', thumbURL(resolveImg(thumbURL(resolveImg(raw)))).indexOf('images/images'), -1);
// 外链 / gif / 空值
expect('外链直通', resolveImg('https://x.com/a.jpg'), 'https://x.com/a.jpg');
expect('gif 不进 thumbs', thumbURL('人族/cat.gif'), 'images/人族/cat.gif');
expect('空值', resolveImg(''), '');
console.log(fail === 0 ? 'ALL_OK' : ('FAILED:' + fail));
