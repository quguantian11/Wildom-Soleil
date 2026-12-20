// All responses remain in this document. No service, cookies or storage.
const has=(t,list)=>list.some(k=>t.includes(k))
function match(t){
  t=t.toLowerCase().replace(/\s/gu,'')
  if(!t||has(t,skip))return
  const found=scenes.filter(s=>has(t,s.keys))
  const get=id=>found.find(s=>s.id===id)
  if(get('W05')&&has(t,pos)&&has(t,mix)&&!has(t,['不高兴','不开心']))return get('W05')
  if(get('W05')||(get('W10')&&has(t,neg)))return
  if(found.length===2&&get('W01')&&get('W06'))return get('W06')
  if(found.length===1)return found[0]
}
function intent(t){
 for(const part of t.split(/[，,。！？!?；;\n]|不过现在|但现在|而是/).reverse()){
  if(decline.test(part)||listen.test(part))return 'listen'
  if(help.test(part)&&!/不(?:是|想|需要|要|必)|别再/.test(part))return 'help'
 }
}
function sample(message,history){
 const t=message.normalize('NFKC').replace(/[\s\u200b-\u200d\ufeff]+/gu,'').toLowerCase()
 if(risk.test(t))return {mode:'safety',reply:danger}
 if(medical.test(t)||boundary.test(t))return {mode:'boundary',reply:medical.test(t)?med:bound}
 const demo=reply=>({mode:'demo',reply})
 if(correction.test(message))return demo('刚才我听偏了。谢谢你把这一点告诉我。')
 const users=history.filter(t=>t.role==='user').reverse()
 const mode=intent(message)
 if(mode==='listen'||(!mode&&users.map(t=>intent(t.content)).find(Boolean)==='listen'))
    return demo(history.length?'我在听。话说到这里，停一停也可以。':'嗯，我在听。你可以慢慢说。')
 let card=match(message)
 if(!card&&mode==='help'&&followups.includes(message.replace(/^[ ？?。]+|[ ？?。]+$/gu,''))&&users.length)card=match(users[0].content)
 if(card){
   const answer=card[mode==='help'?'help':'listen']
   return demo(history.some(t=>t.role==='assistant'&&t.content===answer)?'这件事还在你心里。你可以接着说。':answer)
 }
 if(message.includes('心里有点乱'))return demo('心里有些乱的时候，说得零零碎碎也没关系。')
 if(message.includes('总在责怪自己'))return demo('心里那句责怪自己的话，听久了也会累。')
 return demo('你可以按自己的节奏说，想到哪儿就说到哪儿。')
}
let deck=[],last=''
function verse(){
 if(!deck.length){
    deck=scenes.slice()
    for(let n=deck.length-1;n>0;n--){const i=Math.floor(Math.random()*(n+1)); [deck[n],deck[i]]=[deck[i],deck[n]]}
    if(deck.at(-1).id===last)deck.unshift(deck.pop())
 }
 const card=deck.pop()
 last=card.id
 return {id:last,text:card.verse,topic:card.topic}
}
async function fetch(path,opts){
 let data={live:false}
 if(path.startsWith('/api/quotes'))data=verse()
 if(path==='/api/chat'){
   const body=JSON.parse(opts.body)
   data=sample(body.message,body.history)
 }
 return {ok:true,status:200,json:async()=>data}
}
