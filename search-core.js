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
  function filteredSearch(query, records, filters={}) {
    const eligible=records.filter(record=>
      (!filters.kind||record.kind===filters.kind)
      &&(!filters.era||record.eras?.includes(filters.era))
      &&(!filters.place||record.places?.includes(filters.place))
      &&(!filters.level||record.level===filters.level));
    const normalized=normalize(query);
    if(!normalized){
      return {exact:Object.values(filters).some(Boolean)?eligible:[],suggestions:[]};
    }
    const exact=search(normalized,eligible);
    const words=[...new Set(normalized.split(/[^\p{L}\p{N}]+/u).filter(word=>word.length>=2))];
    const suggestions=exact.length||words.length<2?[]:eligible.filter(record=>{
      const labels=new Set(normalize(record.title+" "+record.terms).split(/[^\p{L}\p{N}]+/u));
      return words.every(word=>labels.has(word));
    }).slice(0,20);
    return {exact,suggestions};
  }
  const api={normalize,match,search,filteredSearch};if(typeof module==="object")module.exports=api;else root.ArihaSearch=api;
})(globalThis);
