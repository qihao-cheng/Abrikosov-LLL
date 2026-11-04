import fs from 'node:fs/promises'
import path from 'node:path'
import http from 'node:http'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { spawn } from 'node:child_process'
import { createRequire } from 'node:module'

const toolsRoot = path.dirname(fileURLToPath(import.meta.url))
const notesRoot = path.resolve(toolsRoot, '..')
const projectRoot = notesRoot
const runtime = path.join(notesRoot, '.quartz')
const content = path.join(runtime, 'content')
const output = path.join(runtime, 'public')
const requireQuartz = createRequire(path.join(runtime, 'package.json'))
const YAML = requireQuartz('yaml')
const settings = { title: '调和分析与泛函分析', port: 8096 }
const action = process.argv[2] ?? 'serve'
const portAt = process.argv.indexOf('--port')
const port = portAt < 0 ? settings.port : Number(process.argv[portAt + 1])
const shouldOpen = process.argv.includes('--open')
if (!['serve', 'build'].includes(action) || !Number.isInteger(port) || port < 1024 || port > 65535) {
  throw new Error('Usage: notes-site.mjs [serve|build] --port 8096 [--open]')
}
function inside(base, relative) {
  const target = path.resolve(base, relative)
  const delta = path.relative(base, target)
  if (!delta || delta.startsWith('..') || path.isAbsolute(delta)) throw new Error('Unbounded generated path: ' + relative)
  return target
}
const exists = target => fs.access(target).then(() => true, () => false)
async function writeChanged(target, bytes) {
  const old = await fs.readFile(target).catch(error => error.code === 'ENOENT' ? null : Promise.reject(error))
  if (old && old.equals(Buffer.from(bytes))) return
  await fs.mkdir(path.dirname(target), { recursive: true })
  await fs.writeFile(target, bytes)
}
async function walk(directory, prefix = '') {
  const result = []
  for (const entry of await fs.readdir(directory, { withFileTypes: true })) {
    if (entry.name.startsWith('.') || ['tools', 'latex', 'build', 'verification', 'node_modules', '__pycache__'].includes(entry.name) || entry.isSymbolicLink()) continue
    const relative = prefix ? prefix + '/' + entry.name : entry.name
    if (entry.isDirectory()) result.push(...await walk(path.join(directory, entry.name), relative))
    else if (entry.isFile()) result.push(relative)
  }
  return result
}
async function stage() {
  const generated = new Map()
  const sections = new Map()
  for (const relative of await walk(projectRoot)) {
    if (!/\.(md|pdf|png|svg|jpe?g|webp|gif|bib|json|zip|tex)$/i.test(relative)) continue
    let bytes = await fs.readFile(path.join(projectRoot, relative))
    if (relative.endsWith('/paper.md')) {
      const body = bytes.toString('utf8')
      const frontmatter = body.match(/^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/)
      const title = (frontmatter ? YAML.parse(frontmatter[1])?.title : null) ?? path.basename(path.dirname(relative))
      const section = relative.startsWith('papers/') ? relative.split('/')[1] : 'other'
      if (!sections.has(section)) sections.set(section, [])
      const link = '- [' + title + '](<' + relative + '>) · [PDF](<' + path.posix.join(path.posix.dirname(relative), 'source.pdf') + '>)'
      sections.get(section).push(link)
    }
    generated.set(relative, bytes)
  }
  // Copy explicitly linked source downloads without publishing raw OCR chunks
  // as additional reading pages. Resolve each path inside this project only.
  for (const [relative, bytes] of generated) {
    if (!relative.endsWith('.md')) continue
    for (const match of bytes.toString('utf8').matchAll(/\]\((?:<([^>]+)>|([^\s)]+))\)/g)) {
      const link = match[1] ?? match[2]
      if (/^(?:[a-z]+:|\/|#)/i.test(link)) continue
      const local = path.posix.normalize(path.posix.join(path.posix.dirname(relative), decodeURIComponent(link.split('#')[0])))
      if (!/\.(pdf|zip|tex|py|json|bib|png|svg|jpe?g|webp|gif)$/i.test(local) && !local.endsWith('/README.md')) continue
      const source = inside(projectRoot, local)
      if (!local.split('/').some(part => part.startsWith('.')) && await exists(source)) generated.set(local, await fs.readFile(source))
    }
  }
  const headings = { '00_openai_090': 'Problem 090 手稿', '01_physics_GL': 'Ginzburg–Landau 与涡旋格子',
    '02_bridge': '结晶与重整化能量', '03_fourier_LP': 'Fourier 分析与线性规划',
    '04_related': '二维格子能量', '05_stability': '定量稳定性及相关文献', other: '其他分析文献' }
  const catalog = ['---', 'title: 全部论文', '---', '', '[阅读首页](index.md) · [文献综述](literature_review.md)', '', '点击题名直接阅读正文；PDF 保留原版排版。证明标题可以点击展开。', '']
  for (const section of [...sections.keys()].sort()) {
    catalog.push('## ' + (headings[section] ?? section), '', ...sections.get(section), '')
  }
  generated.set('library.md', Buffer.from(catalog.join('\n')))
  generated.set('index.md', await fs.readFile(path.join(toolsRoot, 'reading-home.md')))
  const manifestPath = path.join(runtime, 'staged-files.json')
  const previous = JSON.parse(await fs.readFile(manifestPath, 'utf8').catch(error => error.code === 'ENOENT' ? '[]' : Promise.reject(error)))
  for (const [relative, bytes] of generated) await writeChanged(inside(content, relative), bytes)
  for (const relative of previous) {
    if (!generated.has(relative)) await fs.unlink(inside(content, relative)).catch(error => { if (error.code !== 'ENOENT') throw error })
  }
  await fs.writeFile(manifestPath, JSON.stringify([...generated.keys()], null, 2))
  return { count: generated.size }
}
function runBuild() {
  return new Promise((resolve, reject) => {
    const child = spawn(process.execPath, [path.join(runtime, 'quartz/bootstrap-cli.mjs'), 'build', '-d', content, '-o', output, '--concurrency', '1'], { cwd: runtime, stdio: 'inherit', windowsHide: true })
    child.once('error', reject)
    child.once('exit', code => code === 0 ? resolve() : reject(new Error('Quartz build failed: ' + code)))
  })
}
function openUrl(url) {
  const child = spawn('powershell.exe', ['-NoLogo', '-NoProfile', '-Command', "Start-Process '" + url + "'"], { windowsHide: true, stdio: 'ignore' })
  child.on('error', () => console.log('Open in your browser: ' + url))
}
const state = { project: projectRoot, title: settings.title, ready: false, building: false, error: null, revision: 0 }
const streams = new Set()
let queue = Promise.resolve()
let pendingBuild = false
async function build() {
  state.building = true
  state.error = null
  try {
    const { count } = await stage()
    await runBuild()
    if (!await exists(path.join(output, 'index.html'))) {
      throw new Error('Quartz returned without the site entry page. Check content discovery and ignore rules.')
    }
    state.ready = true
    state.revision++
    await fs.writeFile(path.join(runtime, 'preview-status.json'), JSON.stringify(state, null, 2))
    for (const stream of streams) stream.write('event: updated\ndata: ' + state.revision + '\n\n')
    console.log('Ready: ' + count + ' staged source files.')
  } catch (error) { state.error = error.message; throw error }
  finally { state.building = false }
}
function requestBuild() {
  if (pendingBuild) return queue
  pendingBuild = true
  const task = queue.then(() => { pendingBuild = false; return build() })
  queue = task.catch(() => {})
  return task
}
const mime = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json', '.pdf': 'application/pdf', '.jpg': 'image/jpeg', '.png': 'image/png', '.gif': 'image/gif', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.py': 'text/plain; charset=utf-8', '.md': 'text/plain; charset=utf-8', '.tex': 'text/plain; charset=utf-8', '.bib': 'text/plain; charset=utf-8', '.zip': 'application/zip', '.log': 'text/plain; charset=utf-8' }
const url = 'http://127.0.0.1:' + port
if (action === 'build') {
  const active = await fetch(url + '/__status', { signal: AbortSignal.timeout(800) }).then(response => response.json()).catch(() => null)
  if (active?.project === projectRoot) {
    const result = await fetch(url + '/__build', { method: 'POST' })
    if (!result.ok) throw new Error(await result.text())
    console.log('Built through the running project preview.')
  } else {
    await requestBuild()
  }
} else {
  const previous = await fetch(url + '/__status', { signal: AbortSignal.timeout(800) }).then(response => response.json()).catch(() => null)
  if (previous?.project === projectRoot) {
    console.log('The project preview is already running: ' + url)
    if (shouldOpen) openUrl(url)
  } else {
    const server = http.createServer(async (request, response) => {
      try {
        const requestPath = decodeURIComponent(new URL(request.url, url).pathname)
        if (requestPath === '/__status') { response.setHeader('Content-Type', 'application/json'); response.end(JSON.stringify(state)); return }
        if (requestPath === '/__build' && request.method === 'POST') {
          try { await requestBuild(); response.end(JSON.stringify(state)) }
          catch (error) { response.writeHead(500); response.end(error.message) }
          return
        }
        if (requestPath === '/__events') {
          response.writeHead(200, { 'Content-Type': 'text/event-stream', 'Cache-Control': 'no-cache', Connection: 'keep-alive' })
          response.write(': connected\n\n')
          streams.add(response)
          request.on('close', () => streams.delete(response))
          return
        }
        if (!['GET', 'HEAD'].includes(request.method)) { response.writeHead(405); response.end(); return }
        let target = requestPath === '/' ? path.join(output, 'index.html') : inside(output, requestPath.replace(/^\/+/, ''))
        if (!await exists(target)) target += '.html'
        if (await exists(target) && (await fs.stat(target)).isDirectory()) target = path.join(target, 'index.html')
        if (!await exists(target)) {
          response.writeHead(state.ready ? 404 : 503, { 'Content-Type': 'text/html; charset=utf-8' })
          response.end(state.ready ? 'Not found' : '<p>Preparing the notes...</p><script>setTimeout(()=>location.reload(),2000)</script>')
          return
        }
        let bytes = await fs.readFile(target)
        if (target.endsWith('.html')) bytes = Buffer.from(bytes.toString('utf8').replace('</body>', '<script>new EventSource("/__events").addEventListener("updated",()=>location.reload())</script></body>'))
        response.writeHead(200, { 'Content-Type': mime[path.extname(target)] ?? 'application/octet-stream', 'Cache-Control': 'no-cache', 'Content-Length': bytes.length, 'X-Content-Type-Options': 'nosniff' })
        response.end(request.method === 'HEAD' ? undefined : bytes)
      } catch { response.writeHead(403); response.end('Unavailable path') }
    })
    await new Promise((resolve, reject) => { server.once('error', reject); server.listen(port, '127.0.0.1', resolve) })
    console.log('Local preview: ' + url)
    await requestBuild()
    if (shouldOpen) openUrl(url)
    const { default: chokidar } = await import(pathToFileURL(requireQuartz.resolve('chokidar')))
    const watcher = chokidar.watch(notesRoot, { ignoreInitial: true, followSymlinks: false, ignored: target => path.relative(notesRoot, target).split(/[\\/]/).some(part => part.startsWith('.') || ['tools', 'latex', 'build', 'verification', 'node_modules'].includes(part)), awaitWriteFinish: { stabilityThreshold: 500, pollInterval: 100 } })
    let timer
    watcher.on('all', (_event, target) => {
      if (!/\.(md|pdf|png|svg|jpe?g|webp|bib|json)$/i.test(target)) return
      clearTimeout(timer)
      timer = setTimeout(() => requestBuild().catch(error => console.error(error.message)), 400)
    })
    watcher.on('error', error => console.error('Watcher:', error.message))
    async function close() {
      clearTimeout(timer)
      await watcher.close()
      await queue
      for (const stream of streams) stream.end()
      server.closeAllConnections()
      await new Promise(resolve => server.close(resolve))
      process.exit(0)
    }
    process.once('SIGINT', close)
    process.once('SIGTERM', close)
    console.log('Keep this console open. Saving Markdown rebuilds the site. Ctrl+C stops the preview.')
  }
}
