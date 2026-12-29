import {mount} from './experience'
import '../../web/style.css'
import {useEffect,useRef,useState} from 'react';
import {ArrowUpRight, BookOpen, MessageCircle} from 'lucide-react';
function Chat({home,language,catalog}:{home:()=>void;language:string;catalog:boolean}){
 const ref=useRef<HTMLDivElement>(null)
 useEffect(()=>{if(ref.current)return mount(ref.current,false,home,language,catalog)},[])
 return <div ref={ref}/>
}
export default function App(){
 const [tab,setTab]=useState<'home'|'chat'|'wisdom'>('home')
 const [lang,setLang]=useState('zh-CN')
 function nav(t:typeof tab){setTab(t);window.scrollTo({top:0,behavior:'smooth'})}
 if(tab!=='home')return <Chat language={lang} home={()=>nav('home')} catalog={tab==='wisdom'}/>
 return <div className="shell"><header className="header"><button className="wordmark" onClick={()=>nav('home')}><i className="soleil-mark" aria-hidden="true"/><span>问光<small>Wildom Soleil</small></span></button><nav><button onClick={()=>nav('chat')}>心语对话</button><button onClick={()=>nav('wisdom')}>来源目录</button><button className="lang" onClick={()=>setLang(lang==='zh-CN'?'zh-TW':'zh-CN')}>{lang==='zh-CN'?'简体':'繁體'}</button></nav></header>
 {tab==='home'&&<><main className="hero"><div className="eyebrow"><span/> A QUIET SPACE FOR YOUR MIND</div><h1>给心一个<br/><em>安静的地方。</em></h1><p className="lead">有话，可以慢慢说。<br/>也可以从一本书的出处开始。</p><div className="entry-grid"><button className="entry entry-main" onClick={()=>nav('chat')}><span>01 / LISTEN</span><MessageCircle/><strong>心语对话</strong><small>有烦恼，可以说说。</small><b>开始倾诉 <ArrowUpRight size={17}/></b></button><button className="entry" onClick={()=>nav('wisdom')}><span>02 / SOURCES</span><BookOpen/><strong>来源目录</strong><small>按书名、分册或主题查找。</small><b>查阅题录 <ArrowUpRight size={17}/></b></button></div></main><section className="below"><div><span className="eyebrow">Rooted in Eastern wisdom</span><h2>以智慧为灯，<br/>以温柔为伴。</h2><p>尊重不同传统，也尊重每个人自己的生活经验。这里不占卜、不预测，也不替代专业帮助。</p></div><div className="seal"><i className="soleil-mark" aria-hidden="true"/><span>Wildom<br/>Soleil</span><small>东方智慧 · 慢慢探索</small></div></section></>}
 <footer><span>问光 Wildom Soleil</span><small>Thoughtful words. A little more room to breathe.</small><p>AI 生成内容仅供一般性陪伴与信息参考，不构成医疗或心理治疗建议。</p></footer></div>
}