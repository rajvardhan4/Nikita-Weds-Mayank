const tf=require('./npm/node_modules/@tensorflow/tfjs/dist/tf.node.js');const wasm=require('./npm/node_modules/@tensorflow/tfjs-backend-wasm/dist/tf-backend-wasm.node.js');const fs=require('fs');const sharp=require('./npm/node_modules/sharp');
class MM extends tf.layers.Layer{constructor(a){super(a||{});this.beta=a.beta}call(i){return tf.mul(Array.isArray(i)?i[0]:i,this.beta)}computeOutputShape(s){return s}static get className(){return 'MultiplyBeta'}}
class PS extends tf.layers.Layer{constructor(a){super(a||{});this.scale=a.scale}computeOutputShape(s){return [s[0],null,null,3]}call(i){return tf.depthToSpace(Array.isArray(i)?i[0]:i,this.scale,'NHWC')}static get className(){return 'PixelShuffle'+(process.env.S||2)+'x'}}
tf.serialization.registerClass(MM);tf.serialization.registerClass(PS);
const S=+process.env.S||2;
(async()=>{wasm.setWasmPaths(__dirname+'/npm/node_modules/@tensorflow/tfjs-backend-wasm/dist/');await tf.setBackend('wasm');
const D=`npm/node_modules/@upscalerjs/esrgan-thick/models/x${S}/`;const mj=JSON.parse(fs.readFileSync(D+'model.json'));const w=Buffer.concat(mj.weightsManifest.flatMap(g=>g.paths).map(p=>fs.readFileSync(D+p)));
const m=await tf.loadLayersModel({load:async()=>({modelTopology:mj.modelTopology,weightSpecs:mj.weightsManifest.flatMap(g=>g.weights),weightData:w.buffer.slice(w.byteOffset,w.byteOffset+w.length)})});
const [n,k,K]=[process.argv[2],+process.argv[3]||0,+process.argv[4]||1];const {data,info}=await sharp(n+'.png').removeAlpha().raw().toBuffer({resolveWithObject:true});const {width:W,height:H}=info;const x=tf.tensor3d(new Uint8Array(data),[H,W,3],'int32').toFloat();const T=+process.env.T||96,P=8;let i=0,t=Date.now();const out=[];
for(let y=0;y<H;y+=T)for(let u=0;u<W;u+=T){if(i++%K!==k)continue;const y0=Math.max(0,y-P),x0=Math.max(0,u-P),y1=Math.min(H,y+T+P),x1=Math.min(W,u+T+P);
const o=tf.tidy(()=>m.predict(x.slice([y0,x0,0],[y1-y0,x1-x0,3]).expandDims(0)).squeeze([0]).slice([(y-y0)*S,(u-x0)*S,0],[Math.min(T,H-y)*S,Math.min(T,W-u)*S,3]).clipByValue(0,255).round().toInt());
await sharp(Buffer.from(Uint8Array.from(await o.data())),{raw:{width:o.shape[1],height:o.shape[0],channels:3}}).png().toFile(`up/${n}_${u}_${y}.png`);o.dispose()}
console.log(n,k,tf.getBackend(),(Date.now()-t)/1000)})()
