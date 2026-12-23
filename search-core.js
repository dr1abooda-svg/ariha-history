/* Shared Arabic matching and ranked lookup. This is also exercised by Node tests. */
(function(root){
  "use strict";
  const normalize=v=>String(v??"").normalize("NFKC").toLowerCase()
    .replace(/[\u064b-\u065f\u0670ـ\u06d6-\u06ed]/g,"").replace(/[أإآٱ]/g,"ا").replace(/ى/g,"ي")
    .replace(/[٠-٩]/g,c=>String(c.charCodeAt(0)-0x660)).replace(/[۰-۹]/g,c=>String(c.charCodeAt(0)-0x6f0))
    .replace(/عبد\s*(ال[\p{L}]+)/gu,"عبد $1").replace(/(^|\s)(?:ابن|ولد)(?=\s|$)/g,"$1بن")
    .replace(/\s+/g," ").trim();
  const match=(q,v)=>normalize(v).includes(normalize(q));
  function rank(q,r){
    const k=normalize(q),id=normalize(r.id),t=normalize(r.title);
    if(k===id)return 0;
    if(k===t)return 1;
    if(t.startsWith(k))return 2;
    if(t.includes(k))return 3;
    return match(k,r.terms)?4:Infinity;
  }
  function search(q,records){if(!normalize(q))return [];return records.map(r=>({r,s:rank(q,r)})).filter(a=>Number.isFinite(a.s)).sort((a,b)=>a.s-b.s).map(a=>a.r)}
  const api={normalize,match,search};if(typeof module==="object")module.exports=api;else root.ArihaSearch=api;
})(globalThis);
