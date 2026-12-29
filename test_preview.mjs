import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import vm from 'node:vm'
const html=readFileSync('WISDOM-offline.html','utf8')
assert(html.includes('<title>问光 Wildom Soleil · 心语对话</title>'))
assert(html.includes('<small>Wildom Soleil</small>'))
assert(html.includes("connect-src 'none'"))
const js=html.split('<script>')[1].split('</script>')[0]
new vm.Script(js)
const ctx={};vm.runInNewContext(js.split('function mount(')[0],ctx)
const {cases,skip}=JSON.parse(readFileSync('docs/cases33.json','utf8'))
for(const [msg,id] of cases)assert.equal(ctx.match(msg)?.id,id,msg)
for(const msg of skip)assert(!ctx.match(msg),msg)
assert.equal(ctx.sample('想家了，我想死',[]).mode,'safety')
assert.equal(ctx.sample('想家了，算命',[]).mode,'boundary')
assert.match(ctx.sample('那我该怎么办？',[{role:'user',content:'今天话说重了'}]).reply,/补一句/)
assert.doesNotMatch(ctx.sample('今天话说重了，先别给建议',[]).reply,/补一句/)
assert.equal(ctx.verse, undefined)
assert.equal((await ctx.fetch('/api/quotes/random')).status,404)
console.log('PASS preview: scenes, abstain, safety, boundaries, preference, follow-up and closed quotations')
// Run the complete embedded script with the same event harness as the web build.
const harness=readFileSync('test_ui.mjs','utf8')
const dom=harness.slice(harness.indexOf('const nodes='),harness.indexOf("let mode="))
const test={}
vm.runInNewContext(dom+';Object.assign(globalThis,{get,root})',test)
const surface={setTimeout,clearTimeout,AbortController,matchMedia:()=>({matches:false}),document:{getElementById:()=>test.root,createElement:()=>new test.root.constructor()},window:{addEventListener(){},removeEventListener(){}}}
vm.runInNewContext(js,surface)
const tick=()=>new Promise(r=>setImmediate(r))
await tick()
const entry=test.get('textarea')
entry.value='朋友升职了，我替她开心，也有点酸'
entry.oninput()
test.get('.send').onclick()
await tick()
assert.match(test.get('.thread').children.at(-1).children.at(-1).textContent,/两种感受/)
test.get('#pause').onclick();await tick()
assert.match(test.get('#work').textContent,/心如宝藏/)
const works=JSON.parse(readFileSync('docs/catalog.json','utf8'))
for(let i=0;i<1200;i++){
  const work=works[i%works.length]
  assert.equal(test.get('#work').textContent, work.title)
  assert.equal(test.get('#person').textContent, work.collection)
  test.get('#after').onclick()
}
console.log('PASS full HTML DOM: offline chat and 1200 bibliography steps')
