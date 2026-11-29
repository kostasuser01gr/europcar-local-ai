import test from "node:test";
import assert from "node:assert/strict";
import {validateModel,canRun,validateRequest} from "./policy.mjs";
const endpoint="http://localhost:11434/v1/chat/completions",model="qwen3.5:0.8b";
const req={method:"POST",body:JSON.stringify({model,max_tokens:999})};
test("local origin and model allowlist",()=>{assert.equal(canRun("http://localhost:8787"),true);assert.equal(canRun("https://local-ai-workspace.vercel.app"),false);assert.equal(canRun("http://localhost.example.com:8787"),false);assert.equal(validateModel(model),model);assert.throws(()=>validateModel("remote"));});
test("bounded loopback requests only",()=>{const r=validateRequest(endpoint,req,model);assert.equal(JSON.parse(r.body).max_tokens,512);assert.equal(r.redirect,"error");assert.throws(()=>validateRequest("https://example.com/v1/chat/completions",req,model));assert.throws(()=>validateRequest(endpoint,{...req,method:"GET"},model));assert.throws(()=>validateRequest(endpoint,{...req,body:JSON.stringify({model:"other"})},model));assert.throws(()=>validateRequest(endpoint,{...req,body:JSON.stringify({model,tools:[{}]})},model));assert.throws(()=>validateRequest(endpoint,{...req,body:"x".repeat(33000)},model));});
