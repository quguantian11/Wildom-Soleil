import {stripTypeScriptTypes} from 'node:module'
import {readFileSync,writeFileSync} from 'node:fs'

const source=readFileSync('frontend/src/experience.ts','utf8')
const pattern="import catalog from '../../docs/catalog.json'"
if(!source.includes(pattern)) throw Error('Missing catalog import')
const catalog=JSON.parse(readFileSync('docs/catalog.json','utf8'))
const fields=['collection','note','retrieval_enabled','status','title','url']
for(const work of catalog){
  if(Object.keys(work).sort().join()!==fields.join() || work.retrieval_enabled!==false ||
     fields.slice(0,2).concat(fields.slice(3)).some(k=>typeof work[k]!=='string') ||
     !work.title.trim() || !work.collection.trim()) throw Error('Unexpected catalog fields')
}
// Inline metadata only. Escape '<' so a title cannot close the standalone script.
const literal=JSON.stringify(catalog).replaceAll('<','\\u003c')
const js=stripTypeScriptTypes(source.replace(pattern,()=> 'const catalog='+literal))
writeFileSync('web/app.js',js+"\nmount(document.getElementById('root'));\n")
