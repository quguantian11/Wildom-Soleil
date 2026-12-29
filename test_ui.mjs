// No external packages: exercise the shipped event handlers with a small DOM double.
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import vm from 'node:vm'
const source=readFileSync('web/app.js','utf8')
const nodes=new Map(),calls=[], choices=[]
const get=s=>nodes.get(s)
class Element {
  children=[];value='';textContent='';disabled=false;classList={toggle:()=>{}}
  get childElementCount(){return this.children.length}
  set innerHTML(s){
    for(const [,field,tag] of s.matchAll(/(class|id)="([^"]+)"/g)){
      nodes.set((field==='id'?'#':'.')+tag,new Element())
    }
    nodes.set('textarea',new Element());nodes.set('blockquote',new Element())
    choices.push(Object.assign(new Element(),{textContent:'心里有点乱'}))
  }
  querySelector(s){return get(s)}
  querySelectorAll(){return choices}
  append(c){c.parent=this;this.children.push(c)}
  remove(){this.parent.children=this.parent.children.filter(el=>el!==this)}
  replaceChildren(){this.children=[]}
  setAttribute(){}
  focus(){}
}
const root=new Element()
const tokens=new Set(), props=new Map()
root.classList.toggle=(k,on)=>on?tokens.add(k):tokens.delete(k)
root.style={setProperty:(k,v)=>props.set(k,v),removeProperty:k=>props.delete(k)}
const viewport={height:405,scale:1,addEventListener(){},removeEventListener(){}}
let mode='ok',resolve
const reply=(data,status=200)=>({ok:status===200,json:async()=>data,status})
const fetch=async (url,opts)=>{
  if(url==='/api/status')return reply({live:true})
  assert.equal(url,'/api/chat')
  assert.equal(opts.headers['X-Wisdom'],'token')
  calls.push(JSON.parse(opts.body))
  if(mode==='slow')return new Promise(r=>{resolve=r})
  if(mode==='limit')return reply({mode:'limited',reply:'稍后再试'},429)
  if(mode==='boundary')return reply({mode:'safety',reply:'安全支持'})
  return reply({mode:'live',reply:'我听到了。'})
}
const location={hash:'#token',pathname:'/'}
const ctx={fetch,location,history:{replaceState:()=>{}},sessionStorage:{setItem:()=>{}},confirm:()=>true,
  setTimeout,clearTimeout,AbortController,matchMedia:()=>({matches:false}),
  document:{getElementById:()=>root,createElement:()=>new Element()},
  window:{visualViewport:viewport,addEventListener:()=>{},removeEventListener:()=>{}}}
const tick=()=>new Promise(r=>setImmediate(r))
vm.runInNewContext(source.replace('export function mount','function mount'),ctx)
await tick()
const entry=get('textarea'),send=get('.send'),thread=get('.thread')
function type(s){entry.value=s;entry.oninput()}
async function submit(s){type(s);send.onclick();await tick()}
choices[0].onclick()
assert.equal(entry.value,'心里有点乱')
ctx.document.activeElement=entry;entry.onfocus()
assert(tokens.has('typing'));assert.equal(props.get('--available'),'405px')
let kept=false
send.onpointerdown({button:0,preventDefault(){kept=true}})
assert(kept)
kept=false
get('.clear').onpointerdown({button:0,preventDefault(){kept=true}})
assert(kept)
ctx.document.activeElement=null;entry.onblur()
assert(!tokens.has('typing'));assert(!props.has('--available'))
type('还没写完');choices[0].onclick();assert.equal(entry.value,'还没写完')
type('心里有点乱')
entry.onkeydown({key:'Enter',isComposing:true})
assert.equal(calls.length,0)
await submit('第一句')
get('#pause').onclick();await tick()
assert.match(get('#work').textContent,/心如宝藏/)
get('#after').onclick()
assert.match(get('#work').textContent,/活着即是迈向死亡/)
assert.ok(get('#person').textContent.trim())
get('#save').onclick()
get('#shelf').onclick()
assert.match(get('#resultCount').textContent,/共 1 条/)
get('#save').onclick()
assert.equal(get('#reference').hidden,true)
get('#shelf').onclick()
get('#query').value='慈城罗珠'
get('#query').oninput()
assert.match(get('#work').textContent,/心如宝藏/)
get('#listen').onclick()
assert.equal(thread.children.length,2)
for(let i=2;i<6;i++)await submit('消息'+i)
assert.deepEqual(calls.map(c=>c.history.length),[0,2,4,6,6])
assert.equal(calls[4].history[0].content,'消息2')
mode='limit';await submit('失败')
assert.equal(entry.value,'失败')
mode='ok';await submit('重试')
assert.equal(calls.at(-1).history.at(-2).content,'消息5')
mode='slow';await submit('正在等待')
const previous=calls.length
await submit('重复发送')
assert.equal(calls.length,previous)
get('.clear').onclick()
resolve(reply({mode:'live',reply:'迟到的回复'}));await tick()
assert.equal(thread.children.length,0)
mode='ok';await submit('新话题')
assert.deepEqual(calls.at(-1).history,[])
mode='boundary';await submit('紧急情况')
mode='ok';await submit('新问题')
assert.deepEqual(calls.at(-1).history,[])
console.log('PASS UI DOM double: draft, IME, tabs, 3-turn window, 429, double-send, clear, stale response, safety reset')
