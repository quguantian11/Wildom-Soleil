import {stripTypeScriptTypes} from 'node:module'
import {readFileSync,writeFileSync} from 'node:fs'
const js=stripTypeScriptTypes(readFileSync('frontend/src/experience.ts','utf8'))
writeFileSync('web/app.js',js+"\nmount(document.getElementById('root'));\n")
