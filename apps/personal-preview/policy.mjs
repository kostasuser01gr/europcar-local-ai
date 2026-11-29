export function validateModel(model){if(!["qwen3.5:0.8b","qwen3.5:2b"].includes(model))throw new Error("Unapproved model ID");return model;}

export function canRun(origin){return origin==="http://localhost:8787"||origin==="http://127.0.0.1:8787";}

export function validateRequest(url,init,model){if(String(url)!=="http://localhost:11434/v1/chat/completions"||String(init?.method).toUpperCase()!=="POST")throw new Error("Blocked non-local model request");if(typeof init.body!=="string"||init.body.length>32768)throw new Error("Request too large or malformed");const body=JSON.parse(init.body);if(body.model!==model)throw new Error("Model mismatch");if(body.tools?.length||body.tool_choice&&body.tool_choice!=="none")throw new Error("Tool execution disabled");body.max_tokens=Math.min(512,Number.isInteger(body.max_tokens)&&body.max_tokens>0?body.max_tokens:512);delete body.max_completion_tokens;return {...init,body:JSON.stringify(body),redirect:"error",credentials:"omit",cache:"no-store"};}
