const {JSDOM}=require(process.env.BACKROOMS_JSDOM||'jsdom');
const fs=require('node:fs');
const assert=require('node:assert/strict');
const home=process.argv[2]||__dirname;
const dom=new JSDOM(fs.readFileSync(home+'/index.html','utf8'),{url:'https://atlas.test/backrooms/?scene=O06',runScripts:'outside-only'});
const w=dom.window,d=w.document,by=id=>d.getElementById(id);
w.eval(fs.readFileSync(home+'/plates.js','utf8'));
const plateIndex=new Map(w.BACKROOMS.scenes.flatMap(o=>Object.values(o.plates).concat(o.clean).map(p=>[p,o.size])));
w.Image=class{
 set src(p){
    this.path=p;
    const [width,height]=plateIndex.get(p)||[0,0];
    this.naturalWidth=width;this.naturalHeight=height;
    Promise.resolve().then(()=>width?this.onload():this.onerror());
 }
};
const drawLog=[];
w.HTMLCanvasElement.prototype.getContext=()=>({
 clearRect(){drawLog.length=0;},
 drawImage(im,...args){drawLog.push([im.path,...args]);}
});
const flush=()=>new Promise(r=>setImmediate(r));
const change=(element,value,event='change')=>{element.value=value;element.dispatchEvent(new w.Event(event,{bubbles:true}));};
(async()=>{
  w.eval(fs.readFileSync(home+'/backrooms.js','utf8'));await flush();
  assert.match(by('status').textContent,/100% exact/);
  assert.equal(drawLog.length,4);assert.deepEqual(drawLog[0].slice(1),[0,0,1020,1542]);
  by('vis-2').click();assert.equal(drawLog.length,3);assert.match(by('status').textContent,/Inspection/);
  d.querySelector('[aria-label="Solo Optional near"]').click();assert.equal(drawLog.length,1);
  assert.match(drawLog[0][0],/foreground_optional/);
  by('reset').click();await flush();
  change(d.querySelector('[aria-label="Swap Background"]'),'W12');await flush();
  assert.equal(drawLog.length,4);assert.match(drawLog[0][0],/W12\/background/);
  const letterbox=drawLog[0].slice(1);
  assert.ok(letterbox[0]>0);assert.equal(letterbox[3],1542);
  assert.ok(Math.abs(letterbox[2]/letterbox[3]-793/1984)<.002);
  change(by('fit'),'native');assert.deepEqual(drawLog[0].slice(1),[114,-221,793,1984]);
  change(by('background'),'clean');await flush();
  assert.match(drawLog[0][0],/W12\/clean/);
  change(by('offset'),'3','input');assert.equal(by('offset-value').value,'3%');
  assert.notEqual(drawLog[3][1],0);
  change(by('scene'),'X08');await flush();assert.match(w.location.search,/scene=X08/);
  assert.match(by('status').textContent,/100% exact/);
  assert.ok(drawLog.every(x=>x[0].includes('X08/')));
  console.log('Passed live logic tests in DOM harness: toggles, solo, swap, aspect fit, native fit, clean donor, offset and scene reset');
})().catch(e=>{console.error(e);process.exitCode=1;});
