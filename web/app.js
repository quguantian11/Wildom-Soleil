                                                     
const catalog=[{"title":"心如宝藏——达摩四论释义（上、下）","collection":"慈诚罗珠堪布","url":"","note":"上、下两册。查阅时分清所引论句与当代讲解。","status":"仅列书名，未附正文","retrieval_enabled":false},{"title":"汉藏佛教视域中的观音崇拜和修持（上）","collection":"沈卫荣","url":"https://www.thepaper.cn/newsDetail_forward_19328962","note":"沈卫荣主讲，侯浩然整理。澎湃新闻于 2022 年 8 月 6 日刊载。","status":"公开篇目，未收录原文","retrieval_enabled":false},{"title":"《活着即是迈向死亡》","url":"https://siddharthasintent.org/publications/chs-living-is-dying/?lang=zh-hans","collection":"宗萨钦哲仁波切","note":"生死与陪伴。中英文版本入口","status":"仅登记官方页面，未导入全文","retrieval_enabled":false},{"title":"毒药就是解药","url":"https://siddharthasintent.org/publications/chs-poison-is-medicine/?lang=zh-hans","collection":"宗萨钦哲仁波切","note":"师生关系与边界。中英文版本入口","status":"仅登记官方页面，未导入全文","retrieval_enabled":false},{"title":"宝性论","url":"https://siddharthasintent.org/publications/chs-buddha-nature/?lang=zh-hans","collection":"宗萨钦哲仁波切","note":"宗萨仁波切讲授，根本文本非其原创","status":"仅登记官方页面，未导入全文","retrieval_enabled":false},{"title":"The Happiness Code for Family Harmony and Social Peace: Illuminating The Classic of Filial Piety with Buddhist Wisdom","url":"https://www.khenposodargye.org/books/ebooks/the-happiness-code-for-family-harmony-and-social-peace-illuminating-the-classic-of-filial-piety-with-buddhist-wisdom/","collection":"索达吉堪布","note":"家庭关系与代际沟通。讲解《孝经》","status":"仅登记官方页面，未导入全文","retrieval_enabled":false},{"title":"When Everything Becomes the Path: A Brief Commentary on the Seven Points of Mind Training","url":"https://www.khenposodargye.org/books/ebooks/when-everything-becomes-the-path-a-brief-commentary-on-the-seven-points-of-mind-training/","collection":"索达吉堪布","note":"修心七要讲解，着重逆境与慈悲","status":"仅登记官方页面，未导入全文","retrieval_enabled":false},{"title":"Eight Verses for Training the Mind","url":"https://www.khenposodargye.org/books/ebooks/eight-verses-for-training-the-mind/","collection":"索达吉堪布","note":"修心八颂讲解，根颂作者朗日塘巴","status":"仅登记官方页面，未导入全文","retrieval_enabled":false},{"title":"Transforming Suffering and Happiness into Enlightenment","url":"https://www.khenposodargye.org/books/ebooks/transforming-suffering-and-happiness-into-enlightenment/","collection":"索达吉堪布","note":"苦乐与转化。原作者与讲解者须分列","status":"仅登记官方页面，未导入全文","retrieval_enabled":false},{"title":"Khenpo’s Diamond — Living with Wisdom, Volume I","url":"https://www.khenposodargye.org/books/ebooks/khenpos-diamond-living-with-wisdom-volume-i/","collection":"索达吉堪布","note":"教言汇编卷一，需逐条核署名","status":"仅登记官方页面，未导入全文","retrieval_enabled":false},{"title":"Khenpo’s Diamond — Living with Wisdom, Volume II","url":"https://www.khenposodargye.org/books/ebooks/khenpos-diamond-living-with-wisdom-volume-ii/","collection":"索达吉堪布","note":"教言汇编卷二，需逐条核署名","status":"仅登记官方页面，未导入全文","retrieval_enabled":false},{"title":"Life and Spirituality","url":"https://khenposodargye.org/books/ebooks/life-and-spirituality/","collection":"索达吉堪布","note":"索达吉堪布编，晋美彭措法王教言。中文 PDF 与 EPUB 入口","status":"仅登记官方页面，未导入全文","retrieval_enabled":false}]
                                        
const landing = `
<header class="top">
  <button class="brand" aria-label="问光 Wildom Soleil 首页"><i class="soleil-mark" aria-hidden="true"></i><span>问光<small>Wildom Soleil</small></span></button>
  <nav aria-label="功能"><button id="listen" aria-pressed="true">心语对话</button><button id="pause" aria-pressed="false">来源目录</button></nav>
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
<section class="bibliography" aria-label="来源目录" hidden>
  <div class="cap">SOURCE CATALOGUE</div>
  <h1>从出处读起</h1>
  <p class="info">安心偈语正在核校。你可以先查书名、讲者和整理者。</p>
  <div class="lookup">
    <input id="query" type="search" aria-label="按书名或人物查找" placeholder="搜索书名或人物" maxlength="120" autocomplete="off">
    <button id="shelf" aria-pressed="false">本页收藏</button>
  </div>
  <div id="resultCount" role="status"></div>
  <article id="reference">
    <div id="person"></div>
    <h2 id="work"></h2>
    <p id="note"></p>
    <p id="visibility"></p>
    <div class="quoteActions">
      <button id="before">上一条</button><button id="after">下一条</button>
      <button id="save">收藏</button><button id="copyRef">复制题录</button>
    </div>
  </article>
</section>
</main>
<div class="foot">问光是 AI 陪伴工具，不能代替专业帮助。请勿输入身份、联系方式或密钥。</div>`

export function mount(root             , local=true, goHome          , language='zh-CN', startInCatalog=false) {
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
  const chat=find('#chat'), bibliography=find('.bibliography'), listen=find('#listen'),pause=find('#pause')
  let pending                     =null, turns       =[], ready=false, disconnected=false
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
  clear.onpointerdown=sendBtn.onpointerdown
  sendBtn.onclick=()=>void send()
  root.querySelectorAll                   ('.choices button').forEach(b=>b.onclick=()=>{
    if(!entry.value.trim())entry.value=b.textContent||''
    update();entry.focus()
  })
  const query=find                  ('#query')
  const shelf=find('#shelf'), save=find('#save'), cite=find('#copyRef')
  const fold=(s       )=>s.normalize('NFKC').toLowerCase().replace(/\s/g,'').replace(/慈城罗珠/g,'慈诚罗珠')
  let selected=0, onlySaved=false
  let matches=catalog
  function renderCatalog(){
    const keyword=fold(query.value || '')
    matches=catalog.filter(work=>(!onlySaved || saved.has(work.title)) &&
      fold(work.collection+work.title+work.note).includes(keyword))
    selected=matches.length?(selected+matches.length)%matches.length:0
    shelf.setAttribute('aria-pressed',String(onlySaved))
    shelf.textContent=onlySaved?'返回全部':'本页收藏 · '+saved.size
    const work=matches[selected]
    find('#reference').hidden=!work
    find('#resultCount').textContent=work?
      '第 '+(selected+1)+' 条 / 共 '+matches.length+' 条':
      onlySaved && saved.size===0?'本页暂无收藏。返回全部，即可收藏题录。':'没有匹配的题录，请换一个关键词。'
    if(!work)return
    find('#work').textContent=work.title
    find('#person').textContent=work.collection
    find('#note').textContent=work.note
    find('#visibility').textContent=work.status
    save.textContent=saved.has(work.title)?'取消收藏':'收藏'
    save.setAttribute('aria-pressed',String(saved.has(work.title)))
    for(const key of ['#before','#after'])find                   (key).disabled=matches.length<2
  }
  query.oninput=()=>{selected=0;renderCatalog()}
  shelf.onclick=()=>{query.value='';selected=0;onlySaved=!onlySaved;renderCatalog()}
  find('#before').onclick=()=>{selected--;renderCatalog()}
  find('#after').onclick=()=>{selected++;renderCatalog()}
  save.onclick=()=>{
    const work=matches[selected]
    if(!work)return
    if(saved.has(work.title))saved.delete(work.title)
    else saved.add(work.title)
    renderCatalog()
  }
  cite.onclick=()=>{
    const item=matches[selected]
    if(item)void copy([item.title,item.collection,item.note,item.status,item.url].filter(Boolean).join(' · '),cite)
  }
  function nav(showCatalog        ){
    chat.hidden=showCatalog
    root.classList.toggle('reading',!showCatalog&&!thread.hidden)
    bibliography.hidden=!showCatalog
    listen.setAttribute('aria-pressed',String(!showCatalog))
    pause.setAttribute('aria-pressed',String(showCatalog))
    if(showCatalog)renderCatalog()
    else thread.scrollTop=thread.scrollHeight
  }
  listen.onclick=()=>nav(false)
  pause.onclick=()=>nav(true)
  find('.brand').onclick=()=>goHome?goHome():nav(false)
  if(startInCatalog)nav(true)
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
