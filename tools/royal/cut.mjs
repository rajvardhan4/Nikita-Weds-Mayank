import {removeBackground} from './npm/node_modules/@imgly/background-removal-node/dist/index.mjs';
import fs from 'fs';import {pathToFileURL} from 'url';
for(const n of ['baraat','bride','ele']){const b=await removeBackground(pathToFileURL(`c_${n}.png`).href,{model:'medium',publicPath:'file://'+process.cwd()+'/npm/node_modules/@imgly/background-removal-node/dist/'});fs.writeFileSync(`o_${n}.png`,Buffer.from(await b.arrayBuffer()));console.log(n)}
