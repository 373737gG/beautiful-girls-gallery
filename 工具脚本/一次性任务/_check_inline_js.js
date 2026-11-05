// 提取 index.html 内联 <script> 做语法检查
const fs = require('fs'), cp = require('child_process'), os = require('os'), path = require('path');
const html = fs.readFileSync('D:/zhumian/工作区/项目归档/美少女图鉴/index.html', 'utf8');
const blocks = [...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m => m[1]);
console.log('script blocks:', blocks.length);
let bad = 0;
blocks.forEach((code, i) => {
  const f = path.join(os.tmpdir(), '_chk' + i + '.js');
  fs.writeFileSync(f, code);
  try {
    cp.execSync(`node --check "${f}"`, { stdio: 'pipe' });
  } catch (e) {
    bad++;
    console.log('BLOCK', i, 'SYNTAX ERROR:\n', e.stderr.toString().slice(0, 500));
  }
});
console.log(bad === 0 ? 'ALL_SCRIPT_OK' : 'ERRORS:' + bad);
