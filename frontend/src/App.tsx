import {mount} from './experience'
import '../../web/style.css'
import {useEffect,useRef,useState} from 'react';
import {ArrowUpRight, Copy, Heart, Menu, Sun, MessageCircle, RefreshCw} from 'lucide-react';
function Chat({home,language}:{home:()=>void;language:string}){
 const ref=useRef<HTMLDivElement>(null)
 useEffect(()=>{if(ref.current)return mount(ref.current,false,home,language)},[])
 return <div ref={ref}/>
}
type Quote={id:string;text:string;topic:string;source:string;source_note:string;review_status:string};
const API='';
export default function App(){
 const [tab,setTab]=useState<'home'|'chat'|'wisdom'>('home'),[quote,setQuote]=useState<Quote|null>(null),[saved,setSaved]=useState<string[]>([]),[lang,setLang]=useState('zh-CN');
 async function getQuote(){try{const r=await fetch(API+'/api/quotes/random');if(!r.ok)throw Error();setQuote(await r.json());}catch{setQuote({id:'fallback',text:'不必急着找到答案，先给此刻的自己一点空间。',topic:'日常安心',source:'问光原创提示语',source_note:'临时体验文案，非经典引文',review_status:'原创待审核'});}}
 const nav=(t:'home'|'chat'|'wisdom')=>{setTab(t);if(t==='wisdom'&&!quote)getQuote();window.scrollTo({top:0,behavior:'smooth'});};
 async function copy(s:string){try{await navigator.clipboard.writeText(s)}catch{}}
 if(tab==='chat')return <Chat language={lang} home={()=>nav('home')}/>
 return <div className="shell"><header className="header"><button className="wordmark" onClick={()=>nav('home')}><i className="soleil-mark" aria-hidden="true"/><span>问光<small>Wildom Soleil</small></span></button><nav><button onClick={()=>nav('chat')}>心语对话</button><button onClick={()=>nav('wisdom')}>安心偈语</button><button className="lang" onClick={()=>setLang(lang==='zh-CN'?'zh-TW':'zh-CN')}>{lang==='zh-CN'?'简体':'繁體'}</button></nav></header>
 {tab==='home'&&<><main className="hero"><div className="eyebrow"><span/> A QUIET SPACE FOR YOUR MIND</div><h1>给心一个<br/><em>安静的地方。</em></h1><p className="lead">有话，可以慢慢说。<br/>不想说话，也可以取一句安心。</p><div className="entry-grid"><button className="entry entry-main" onClick={()=>nav('chat')}><span>01 / LISTEN</span><MessageCircle/><strong>心语对话</strong><small>有烦恼，可以说说。</small><b>开始倾诉 <ArrowUpRight size={17}/></b></button><button className="entry" onClick={()=>nav('wisdom')}><span>02 / PAUSE</span><Sun/><strong>安心偈语</strong><small>心乱时，取一句安心。</small><b>取一句偈语 <ArrowUpRight size={17}/></b></button></div></main><section className="below"><div><span className="eyebrow">Rooted in Eastern wisdom</span><h2>以智慧为灯，<br/>以温柔为伴。</h2><p>尊重不同传统，也尊重每个人自己的生活经验。这里不占卜、不预测，也不替代专业帮助。</p></div><div className="seal"><i className="soleil-mark" aria-hidden="true"/><span>Wildom<br/>Soleil</span><small>东方智慧 · 慢慢探索</small></div></section></>}
 {tab==='wisdom'&&<main className="workspace"><button className="back" onClick={()=>nav('home')}>← 返回首页</button><div className="page-title"><span className="eyebrow">A MOMENT OF STILLNESS</span><h2>安心偈语</h2><p>不求答案，只给心一点空间。</p></div><article className="wisdom-card"><span className="quote-mark">“</span><p className="quote-text">{quote?.text||'点击下方按钮，取一句安心的话。'}</p><div className="quote-source">{quote?`${quote.topic} · ${quote.source}`:'Wildom Soleil · 问光'}</div><div className="quote-actions"><button className="solid" onClick={getQuote}><RefreshCw size={16}/> 再取一句</button><button className="outline" onClick={()=>quote&&setSaved(v=>v.includes(quote.id)?v.filter(x=>x!==quote.id):[...v,quote.id])}><Heart size={16} fill={quote&&saved.includes(quote.id)?'currentColor':'none'}/> {quote&&saved.includes(quote.id)?'已收藏':'收藏'}</button><button className="outline" onClick={()=>quote&&copy(quote.text)}><Copy size={16}/> 复制</button></div><small className="source-note">{quote?.source_note||'内容来源及归属以审核记录为准'} · {quote?.review_status}</small></article></main>}
 <footer><span>问光 Wildom Soleil</span><small>Thoughtful words. A little more room to breathe.</small><p>AI 生成内容仅供一般性陪伴与信息参考，不构成医疗或心理治疗建议。</p></footer></div>
}