                                                     
                                                       
                                        
const landing = `
<header class="top">
  <button class="brand" aria-label="问光 Wildom Soleil 首页"><svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="18"/><circle cx="20" cy="16" r="6" fill="currentColor" stroke="none"/><path d="M4 24Q11 20 20 25T36 23M8 29Q15 26 20 29T32 28M16 33h8"/></svg><span>问光<small>Wildom Soleil</small></span></button>
  <nav aria-label="功能"><button id="listen" aria-pressed="true">心语对话</button><button id="pause" aria-pressed="false">安心偈语</button></nav>
  <span class="status" role="status">正在连接</span>
</header>
<main>
<section id="chat">
  <div class="intro"><div class="cap">A QUIET MOMENT</div><h1>今天，心里还好吗？</h1><p>不用把话想好，想到哪儿就说到哪儿。</p></div>
  <div class="choices"><button>心里有点乱</button><button>总在责怪自己</button><button>只想有人听我说</button></div>
  <div class="thread" role="log" aria-label="本次对话" aria-live="polite" hidden></div>
  <div class="compose">
    <textarea maxlength="3000" aria-label="想说的话" placeholder="此刻，你想说些什么？" autocomplete="off" spellcheck="false"></textarea>
    <div class="bar"><span id="count">0 / 3000</span><button class="clear" hidden>清空对话</button><button class="send" disabled>发送<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 17V3M3 10l7-7 7 7"/></svg></button></div>
  </div>
  <p class="info" id="privacy"></p>
</section>
<section class="verse" hidden>
  <div class="cap">A MOMENT OF STILLNESS</div>
  <div class="seal" aria-hidden="true"></div><blockquote aria-live="polite"></blockquote>
  <p class="info" id="credit"></p>
  <div class="quoteActions"><button class="primary">再取一句</button><button id="save">收藏</button><button id="copyVerse">复制</button></div>
</section>
</main>
<div class="foot">问光是 AI 陪伴工具，不能代替专业帮助。请勿输入身份、联系方式或密钥。</div>`

export function mount(root             , local=true, goHome          , language='zh-CN') {
  const find =                                      (s       )   => {
    const el=root.querySelector   (s)
    if (!el) throw Error('Missing control')
    return el
  }
  root.className='wisdomWeb'
  root.innerHTML=landing
  let ticket=''
  if(local){
    ticket=location.hash.slice(1)
    try {
      if(ticket) sessionStorage.setItem('wisdom-session',ticket)
      else ticket=sessionStorage.getItem('wisdom-session') || ''
    } catch { /* Opening the original link still works when storage is disabled. */ }
    if(location.hash) history.replaceState(null,'',location.pathname)
  }
  const api=(path       ,opts            ={})=>fetch('/api/'+path,{...opts,cache:'no-store',
    headers:{...(local?{'X-Wisdom':ticket}:{}),...(opts.method==='POST'?{'Content-Type':'application/json'}:{})}})
  const thread=find('.thread'), entry=find                     ('textarea'), sendBtn=find                   ('.send')
  const clear=find('.clear'),status=find('.status'), privacy=find('#privacy')
  const chat=find('#chat'), verse=find('.verse'), listen=find('#listen'),pause=find('#pause')
  let pending                     =null, turns       =[], ready=false, disconnected=false
  let quote               =null
  const saved=new Set        ()
  function update(){
    find('#count').textContent=entry.value.length+' / 3000'
    sendBtn.disabled=!ready || !!pending || !entry.value.trim()
    clear.hidden=!thread.childElementCount && !entry.value
    thread.hidden=!thread.childElementCount
    root.classList.toggle('reading',!thread.hidden && !chat.hidden)
    find('.intro').hidden=find('.choices').hidden=!thread.hidden
  }
  function displayMode(live        ){
    status.textContent=live?'千问 · 本机体验':'离线演示'
    status.classList.toggle('on',live)
    privacy.textContent=live?'发送时，本条和最近三轮对话会传至北京百炼。刷新清空本页对话。':'仅展示本地示例，不会调用模型。刷新清空本页对话。'
    ready=true
    update()
  }
  api('status').then(async r=>{
    if(!r.ok)throw Error()
    displayMode((await r.json()).live===true)
  }).catch(()=>{
    status.textContent='未连接'
    privacy.textContent='请从启动窗口提供的本机地址重新打开本页。'
  })
  async function copy(text       ,b            ){
    const label=b.textContent
    try{await navigator.clipboard.writeText(text);b.textContent='已复制'}catch{b.textContent='请选中文字复制'}
    setTimeout(()=>{b.textContent=label},1600)
  }
  function row(msg       ,kind       ,label=''){
    const box=document.createElement('div')
    box.className='row '+kind
    const heading=document.createElement('div')
    heading.className='byline'
    if(label){const tag=document.createElement('small');tag.textContent=label;heading.append(tag);box.append(heading)}
    const bubble=document.createElement('div')
    bubble.className='bubble'
    bubble.textContent=msg
    box.append(bubble)
    if(kind==='assistant'){
      const b=document.createElement('button')
      b.className='copy'
      b.textContent='复制回答'
      b.onclick=()=>void copy(msg,b)
      heading.append(b)
    }
    thread.append(box)
    update()
    thread.scrollTop=thread.scrollHeight
    if(kind!=='user' && box.offsetHeight>thread.clientHeight)
      thread.scrollTop=Math.max(0,box.offsetTop-thread.offsetTop-8)
    return box
  }
  const labels                      ={live:'问光 · 千问',demo:'问光 · 示例',boundary:'陪伴边界',safety:'安全支持',limited:'稍后再试',unavailable:'暂不可用',fallback:'连接提示'}
  async function send(){
    const message=entry.value.trim()
    if(!ready||!message||pending||disconnected)return
    if(/sk-[a-z0-9_-]{12,}/i.test(message)){
      entry.value=''
      row('请勿在对话中粘贴密钥。此条内容没有发送。','error','隐私提醒')
      return
    }
    const ctrl=new AbortController()
    pending=ctrl
    const timer=setTimeout(()=>ctrl.abort(),30000)
    entry.value=''
    row(message,'user')
    const wait=row('正在听……','pending')
    try{
      const r=await api('chat',{method:'POST',signal:ctrl.signal,body:JSON.stringify({message,language,history:turns})})
      if(pending!==ctrl)return
      if(![200,429,503].includes(r.status))throw Error()
      const data       =await r.json()
      if(pending!==ctrl)return
      if(typeof data.reply!=='string'||!data.reply.trim()||!Object.prototype.hasOwnProperty.call(labels,data.mode))throw Error()
      const ok=r.ok&&(data.mode==='live'||data.mode==='demo')
      if(ok){
        turns.push({role:'user',content:message},{role:'assistant',content:data.reply})
        turns=turns.slice(-6)
      }
      if(data.mode==='safety'||data.mode==='boundary')turns=[]
      wait.remove()
      row(data.reply,ok?'assistant':'error',labels[data.mode])
      if(!r.ok||data.mode==='fallback'){if(!entry.value)entry.value=message}
    }catch{
      if(pending!==ctrl)return
      wait.remove()
      if(!entry.value)entry.value=message
      row('暂时没有收到回复。请检查本地服务，没有自动重发。','error','连接提示')
    }finally{
      clearTimeout(timer)
      if(pending===ctrl){pending=null;update()}
    }
  }
  function reset(){
    pending?.abort()
    pending=null
    turns=[]
    entry.value=''
    thread.replaceChildren()
    update()
  }
  clear.onclick=()=>{if(confirm('清空本页对话和草稿？已发送的请求可能仍会消耗额度。'))reset()}
  entry.oninput=update
  entry.onkeydown=e=>{
    if(e.key==='Enter'&&!e.shiftKey&&!e.isComposing&&e.keyCode!==229&&!matchMedia('(pointer:coarse)').matches){
      e.preventDefault()
      if(!e.repeat)void send()
    }
  }
  // Keep the mobile composer stationary between pointer-down and click.
  sendBtn.onpointerdown=e=>{
    if(document.activeElement===entry && e.button===0)e.preventDefault()
  }
  sendBtn.onclick=()=>void send()
  root.querySelectorAll                   ('.choices button').forEach(b=>b.onclick=()=>{
    if(!entry.value.trim())entry.value=b.textContent||''
    update();entry.focus()
  })
  const draw=find                   ('.primary'), save=find                   ('#save'), copyBtn=find                   ('#copyVerse')
  function savedLabel(){save.textContent=quote&&saved.has(quote.id)?'本页已收藏':'收藏'}
  async function getQuote(){
    if(draw.disabled)return
    draw.disabled=save.disabled=copyBtn.disabled=true
    try{
      const r=await api('quotes/random?previous='+encodeURIComponent(quote?.id||''))
      if(!r.ok)throw Error()
      quote=await r.json()             
      find('blockquote').textContent=quote.text
      find('#credit').textContent=quote.topic+' · 问光原创短句'
      savedLabel()
    }catch{find('#credit').textContent='暂时取不到偈语，请稍后再试。'}
    finally{draw.disabled=false;save.disabled=copyBtn.disabled=!quote}
  }
  draw.onclick=()=>void getQuote()
  save.onclick=()=>{if(quote){if(saved.has(quote.id))saved.delete(quote.id);else saved.add(quote.id);savedLabel()}}
  copyBtn.onclick=()=>{if(quote)void copy(quote.text,copyBtn)}
  function nav(isQuote        ){
    chat.hidden=isQuote
    root.classList.toggle('reading',!isQuote&&!thread.hidden)
    verse.hidden=!isQuote
    listen.setAttribute('aria-pressed',String(!isQuote))
    pause.setAttribute('aria-pressed',String(isQuote))
    if(isQuote&&!quote)void getQuote()
    if(!isQuote)thread.scrollTop=thread.scrollHeight
  }
  listen.onclick=()=>nav(false)
  pause.onclick=()=>nav(true)
  find('.brand').onclick=()=>goHome?goHome():nav(false)
  const viewport=window.visualViewport
  function fitKeyboard(){
    if(!viewport)return
    const typing=document.activeElement===entry && viewport.scale===1
    root.classList.toggle('typing',typing)
    if(typing)root.style.setProperty('--available',viewport.height+'px')
    else root.style.removeProperty('--available')
    if(typing&&!thread.hidden)thread.scrollTop=thread.scrollHeight
  }
  viewport?.addEventListener('resize',fitKeyboard)
  entry.onfocus=entry.onblur=fitKeyboard
  window.addEventListener('pagehide',reset)
  return ()=>{viewport?.removeEventListener('resize',fitKeyboard);disconnected=true;window.removeEventListener('pagehide',reset);reset();root.replaceChildren()}
}

mount(document.getElementById('root'));
