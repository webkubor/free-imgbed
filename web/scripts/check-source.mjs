import { statSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import { join } from 'node:path'

const root = fileURLToPath(new URL('../', import.meta.url))
const files = [
  'index.html', 'css/main.css', 'js/app.js', 'favicon.svg',
  'scripts/build-static.mjs', 'scripts/test-delete-function.mjs',
]
const missing = files.filter(file => {
  const stat = statSync(join(root, file), { throwIfNoEntry: false })
  return !stat?.isFile() || !stat.size
})
if (!statSync(join(root, 'functions'), { throwIfNoEntry: false })?.isDirectory()) {
  missing.push('functions/')
}
if (missing.length) {
  console.error('相册快照缺少原始源码：' + missing.join('、'))
  console.error('请核对 web/README.md。公开文档站从 docs/ 构建。')
  process.exitCode = 1
} else {
  console.log('源码入口齐全。还需独立验证管理权限、删除保护和部署目标。')
}
if (process.argv.includes('--deploy')) {
  console.error('快照禁止部署。请先核实当前项目、权限和 R2 绑定。')
  process.exitCode = 1
}
