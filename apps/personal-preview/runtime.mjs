import {validateModel,canRun,validateRequest} from "./policy.mjs";
const $=id=>document.getElementById(id);
const local=canRun(location.origin);
let active=false, busy=false, controller=null;
const status=(s)=>{$("runtimeStatus").textContent=s;};
$("localEnable").disabled=!local;
$("localStop").disabled=true;
if(!local)status("Hosted preview · local inference disabled");
else status("Local mode available · requires staged fx WASM and local Ollama");
window.localAI={
 get active(){return active;},
 get busy(){return busy;},
 cancel(){controller?.abort();},
 async run(prompt,onDelta){
  if(!local||!active||busy)throw new Error("Local engine unavailable or busy");
  if(typeof prompt!=="string"||!prompt.trim()||prompt.length>400)throw new Error("Prompt size limit");
  const model=validateModel($("localModel").value);
  busy=true;controller=new AbortController();const signal=controller.signal;
  $("localStop").disabled=false;$("localEnable").disabled=true;$("localModel").disabled=true;
  const timer=setTimeout(()=>controller?.abort(),120000);let engine;
  try{
   status("Loading local fx WASM…");
   const sdk=await import("./sdk/browser.js");
   if(signal.aborted)throw new Error("Cancelled");
   if(!sdk.supportsJspi())throw new Error("WebAssembly JSPI unsupported; try a compatible desktop browser");
   engine=await sdk.createFxEngine({
    model,modelCatalog:[],
    provider:{name:"ollama_local",baseUrl:"http://localhost:11434/v1",models:{[model]:{contextWindow:2048,maxOutputTokens:512,supportsToolUse:false,supportsVision:false,request:{temperature:0.3}}}},
    instructions:"You are a local personal research assistant. Answer clearly using synthetic information only. No external tools. Do not invent business procedures.",
    tools:[],
    fetch:(url,init)=>fetch(url,validateRequest(url,{...init,signal},model))
   });
   if(signal.aborted)throw new Error("Cancelled");
   status("Local inference · one active turn");
   const turn=engine.prompt(prompt,{signal});
   for await(const ev of turn){if(signal.aborted)break;if(ev.type==="text_delta")onDelta(ev.delta);}
   const result=await turn.result;status("Local turn: "+result.stopReason);
  }catch(error){status(signal.aborted?"Cancelled / timed out":"Local runtime unavailable");throw error;}
  finally{clearTimeout(timer);try{await engine?.close();}finally{busy=false;controller=null;$("localStop").disabled=true;$("localEnable").disabled=!local;$("localModel").disabled=false;}}
 }
};
$("localEnable").onclick=()=>{if(!local||busy)return;active=!active;$("localEnable").textContent=active?"disable local AI":"enable local AI";status(active?"Local mode selected · engine loads on next prompt":"Deterministic demo mode");};
$("localStop").onclick=()=>controller?.abort();
window.addEventListener("pagehide",()=>controller?.abort());
