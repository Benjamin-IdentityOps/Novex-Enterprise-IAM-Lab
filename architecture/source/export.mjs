import {spawn} from "node:child_process";
import {mkdtemp, readFile, writeFile, readdir, rm} from "node:fs/promises";
import {tmpdir} from "node:os";
import {join, resolve} from "node:path";
import {pathToFileURL} from "node:url";
import assert from "node:assert/strict";

const root = resolve(import.meta.dirname, "..");
const profile = await mkdtemp(join(tmpdir(), "novex-gallery-"));
const chrome = join(process.env.ProgramFiles, "Google", "Chrome", "Application", "chrome.exe");
const browser = spawn(chrome, ["--headless=new", "--remote-debugging-port=0",
  "--remote-debugging-address=127.0.0.1", "--no-first-run", "--disable-background-networking", "--disable-component-update",
  "--disable-default-apps", "--no-proxy-server", "--user-data-dir="+profile, "about:blank"],
  {windowsHide:true, stdio:"ignore"});
let socket;
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
try {
  let port;
  for(let attempts=0; attempts<100 && !port; attempts++){
    try {port=(await readFile(join(profile,"DevToolsActivePort"),"utf8")).split("\n")[0];}
    catch {await sleep(100);}
  }
  assert(port, "Chrome DevTools endpoint did not start");
  const tabs = await (await fetch("http://127.0.0.1:"+port+"/json/list")).json();
  socket = new WebSocket(tabs.find(tab=>tab.type==="page").webSocketDebuggerUrl);
  await new Promise((ok,fail)=>{socket.addEventListener("open",ok,{once:true});socket.addEventListener("error",fail,{once:true});});
  const pending = new Map();
  let id=0;
  socket.addEventListener("message",event=>{
    const msg=JSON.parse(event.data);
    if (!pending.has(msg.id)) return;
    const {ok,fail}=pending.get(msg.id);
    pending.delete(msg.id);
    msg.error ? fail(new Error(JSON.stringify(msg.error))) : ok(msg.result);
  });
  function cdp(method,params={}){
    return new Promise((ok,fail)=>{
      pending.set(++id,{ok,fail});
      socket.send(JSON.stringify({id,method,params}));
    });
  }
  async function run(expression){
    const res=await cdp("Runtime.evaluate",{expression,returnByValue:true,awaitPromise:true});
    if(res.exceptionDetails) throw new Error(res.exceptionDetails.text);
    return res.result.value;
  }
  async function loaded(url){
    for(let i=0;i<100;i++){
      if(await run("document.readyState==='complete' && location.href==="+JSON.stringify(url))) return;
      await sleep(50);
    }
    throw new Error("Page did not load: "+url);
  }
  const file = (name)=>pathToFileURL(join(root,name)).href;
  async function go(name){
    const url=file(name);
    const result=await cdp("Page.navigate",{url});
    assert(!result.errorText,result.errorText);
    await loaded(url);
  }
  function viewport(width,height,scale=1){
    return cdp("Emulation.setDeviceMetricsOverride",{width,height,deviceScaleFactor:scale,mobile:false});
  }
  async function capture(name){
    const result=await cdp("Page.captureScreenshot",{format:"png",fromSurface:true});
    await writeFile(join(root,name),Buffer.from(result.data,"base64"));
  }
  await cdp("Page.enable");
  const diagrams=(await readdir(join(root,"diagrams"))).filter(n=>n.endsWith(".svg"));
  assert.equal(diagrams.length,7);
  await viewport(1040,620,2);
  for(const name of diagrams){
    await go("diagrams/"+name);
    const invalid=await run("[...document.querySelectorAll('svg > text')].filter(t=>{const b=t.getBBox();return b.x<0 || b.x+b.width>1040 || b.y+b.height>620}).map(t=>t.textContent)");
    assert.deepEqual(invalid,[],name+" clipped text");
    await capture("diagrams/"+name.replace(".svg",".png"));
  }
  await cdp("Emulation.clearDeviceMetricsOverride");
  await go("reference-print.html");
  const pdf=await cdp("Page.printToPDF",{printBackground:true,preferCSSPageSize:true,displayHeaderFooter:false});
  await writeFile(join(root,"Novex-Architecture-Reference.pdf"),Buffer.from(pdf.data,"base64"));
  await viewport(1536,1140);
  await go("index.html");
  await capture("review/gallery-desktop.png");
  const links=await run("[...document.querySelectorAll('.gallery-card')].map(a=>a.href)");
  assert.equal(new Set(links).size,7);
  for(const [i,link] of links.entries()){
    await go("index.html");
    await run("document.querySelectorAll('.gallery-card')["+i+"].click(); true");
    await loaded(link);
    assert(await run("document.querySelector('.sidebar a[aria-current=page]').href===location.href && document.querySelector('.gallery-card[aria-current=page]').href===location.href && document.querySelector('.diagram img').naturalWidth===1040"));
  }
  for(const [i,link] of links.entries()){
    const from=links[(i+1)%links.length];
    await cdp("Page.navigate",{url:from});
    await loaded(from);
    await run("document.querySelectorAll('.sidebar nav a')["+i+"].click(); true");
    await loaded(link);
    assert(await run("document.querySelectorAll('.export a').length === 4 && document.querySelector('.edition b').textContent === 'ENTERPRISE IAM LAB' && document.querySelector('.edition span').textContent === 'Identity & Access Management Portfolio'"));
  }
  await viewport(390,900);
  await go("index.html");
  await capture("review/gallery-mobile.png");
  const widths=await run("({page:document.documentElement.scrollWidth,viewport:document.documentElement.clientWidth,diagram:document.querySelector('.diagram').scrollWidth,frame:document.querySelector('.diagram').clientWidth})");
  assert(widths.page===widths.viewport && widths.diagram>widths.frame,JSON.stringify(widths));
  await run("document.querySelector('.diagram').scrollIntoView({block:'center'}); true");
  await capture("review/gallery-mobile-diagram.png");
  console.log("PASS: seven 2× PNG exports, combined PDF, seven clicked routes in each navigation set, active states, branding and mobile layout.");
} finally {
  socket?.close();
  browser.kill();
  await new Promise(resolve=>{if(browser.exitCode!==null||browser.signalCode!==null)resolve();else{browser.once("exit",resolve);setTimeout(resolve,2000).unref();}});
  await rm(profile,{force:true,recursive:true,maxRetries:4,retryDelay:100}).catch(()=>{});
}
