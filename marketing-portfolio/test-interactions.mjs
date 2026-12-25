// Offline logic tests with a minimal element stub. Does not simulate layout.
import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const dir=new URL('.',import.meta.url);
const paths={email:'email-lift/Email-Lift.html',marketing:'marketing-analytics/Marketing-Analytics.html',coffee:'starbucks/Dashboard.html',wise:'wise-audit/Search.html',pension:'pension-campaign/Checklist.html'};
function test(key,checks) {
 const page=fs.readFileSync(new URL(paths[key],dir),'utf8');
 const code=page.split('<script>').pop().split('</script>')[0];
 const nodes=new Map();
 class Element{
  constructor(){this.children=[];this.value='';this.style={};this.classList={toggle(){}};this.dataset={};this.validity={valid:true};this.innerHTML='';this.textContent='';this.clientWidth=490;this.hidden=false}
  setAttribute(k,v){this[k]=v}append(...elems){this.children.push(...elems)}
  appendChild(v){this.append(v);return v} add(v){this.append(v);if(this.children.length===1)this.value=v.value}
  set selectedIndex(v){this.value=this.children[v]?.value||''}
  get options(){return this.children}
  replaceChildren(...e){this.children=e;this.value=e[0]?.value||''}
  get valueAsNumber(){return +this.value}
  get lastChild(){return new Element()}
  querySelectorAll(){return []}querySelector(s){return get(s)}focus(){}click(){if(this.onclick)this.onclick({target:this})}
  addEventListener(k,fn){this['on'+k]=fn}
 }
 const get=s=>{if(!nodes.has(s))nodes.set(s,new Element());return nodes.get(s)};
 const document={querySelector:get,querySelectorAll:s=>s==='.step input'?[1,2,3,4].map(i=>get('step'+i)):[],getElementById:s=>get('#'+s),createElement:()=>new Element(),addEventListener(){}};
 const window={innerWidth:1280,addEventListener(){},scrollTo(){},print(){}};
 const saved=[];
 if(key==='email')get('#group').value='All';
 const url=class extends URL{static createObjectURL(b){saved.push(b);return 'blob:test'}};
 const ctx={document,window,assert,get,saved,URL:url,Blob,Option:class{constructor(t,v){this.value=v??t}},setTimeout:()=>{},innerWidth:1280,location:{hash:''},history:{replaceState(){}},console};
 new vm.Script(code+'\n'+checks,{filename:key+'.js'}).runInNewContext(ctx,{timeout:4000});
 console.log(key+' OK');
}
const run=(key,tests)=>{if(!process.argv[2]||process.argv.slice(2).includes(key))test(key,tests)};
run('email',`
$('#reset').click();assert.match($('#scenario').innerHTML,/2,579.31/);
assert.match($('#metrics').innerHTML,/0.68 pp/);
arm=2;metric='visit';render();assert.match($('#readout').innerHTML,/Women/);
$('#group').value="Web";render();assert.equal(cells()[0].n,9373);
$('#export').click();assert.ok(saved[0].size>200);$('#cost').value='';scenario();assert.match($('#scenario').textContent,/Check/);
`);
run('marketing',`
assert.equal(metrics(data).cu,34700); assert.match(get('#report').innerHTML,/2024 vs 2023/);
const chan=group(data,2);assert.equal(chan.length,6);
let a=projection(chan,100000,"Facebook Ads","Google Ads",15,10);
assert.ok(Math.abs(a.reduce((t,r)=>t+r.after,0)-100000)<.001);
assert.ok(a.reduce((t,r)=>t+r.change,0)>0);
assert.equal(projection(chan,10000,"Facebook Ads","Google Ads",0,0).reduce((t,r)=>t+r.change,0),0);
assert.ok(Math.abs(a.reduce((t,r)=>t+r.change,0)-0.8144)<0.0001);
get('#year').value='2024';render();assert.match(get('#report').innerHTML,/Select both years/);
go(1);get('#download').click();assert.ok(saved[0].size>150);
go(2);go(3);go(4);go(5);go(6);go(0);
for(const [id,v] of Object.entries({budget:'100000',from:'Facebook Ads',to:'Google Ads',move:'15',penalty:'10'}))get('#'+id).value=v;
estimate();assert.match(get('#estimate').innerHTML,/Test/);get('#savePlan').click();assert.ok(saved[1].size>150);
get('#to').value='Facebook Ads';estimate();assert.match(get('#estimate').innerHTML,/Check the scenario/);
assert.equal(metrics([]).cpa,null);assert.equal(metrics([]).roas,null)
`);
run('coffee',`
assert.equal(menu.length,33);assert.match(contrast(),/[+]23 g/);
assert.equal(flt().length,33);prep='Iced';updateMenu();assert.equal(flt().length,22);
primary='sugar';updateMenu();assert.match(get('#summary').innerHTML,/Sugar by category/);
minP=29;updateMenu();assert.ok(flt().length<=2);
clear();go('sales');go('data');go('campaign');
for(const [k,v] of Object.entries({vA:'200',vB:'200',cA:'30',cB:'50'}))get('#'+k).value=v;
calc();assert.match(get('#results').innerHTML,/10.00 percentage points/);assert.match(get('#interval').textContent,/95%/);
get('#cB').value='201';calc();assert.match(get('#results').innerHTML,/Check counts/);
assert.equal(get('#interval').textContent,'');go('compare');go('sources');go('menu');
`);
run('pension',`
assert.equal(el('count').textContent,'0 of 4');boxes[0].checked=true;update();assert.equal(el('progress').value,1);boxes.forEach(b=>b.checked=true);update();assert.match(el('message').textContent,/complete/);el('reset').click();assert.equal(el('progress').value,0)
`);
run('wise',`
assert.equal(current.length,6);assert.equal(current[0].extra,264);assert.equal(current[0].p,4.2);
const sample='Top queries,Clicks,Impressions,CTR,Position'+String.fromCharCode(10)+'"cost, abroad",3,"1,000",0.3%,2.5';
assert.equal(parse(sample)[0][2],1000);assert.throws(()=>parse(sample.replace('2.5','-3')));
assert.equal(rank(parse(sample),5,0.05,'top','cost')[0].extra,47);
assert.equal(rank(parse(sample),5,0.05,'far','cost').length,0);
get('#save').click();assert.ok(saved[0].size>200);get('#term').value='upi';draw();assert.equal(current.length,2);
`);
