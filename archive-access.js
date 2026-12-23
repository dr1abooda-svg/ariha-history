/* Local-only guide filtering; no search text is transmitted. */
(() => {
 const form=document.getElementById('accessFilter'); if(!form)return;
 const items=[...document.querySelectorAll('[data-access-card]')];
 const q=document.getElementById('accessQ'),kind=document.getElementById('accessKind'),state=document.getElementById('accessState'),priority=document.getElementById('accessPriority'),count=document.getElementById('accessCount');
 const normalize=s=>String(s||'').toLowerCase().normalize('NFKD').replace(/[\u064b-\u065f\u0670\u0640]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ى/g,'ي').replace(/[\u0660-\u0669]/g,c=>String(c.charCodeAt(0)-0x660)).replace(/[\u06f0-\u06f9]/g,c=>String(c.charCodeAt(0)-0x6f0)).replace(/\p{M}/gu,'');
 function render(){let n=0;const terms=normalize(q.value).trim().split(/\s+/).filter(Boolean);
 for(const item of items){const text=normalize(item.dataset.search);const yes=terms.every(t=>text.includes(t))&&(!kind.value||kind.value===item.dataset.kind)&&(!state.value||state.value===item.dataset.state)&&(!priority.value||priority.value===item.dataset.priority);item.hidden=!yes;if(yes)n++}
 count.textContent=n+' من '+items.length+' بطاقة'+(n?'':' — جرّب مسح الفلاتر أو تغيير الكلمات.');
 }
 form.addEventListener('submit',e=>{e.preventDefault();render()});form.addEventListener('input',render);form.addEventListener('change',render);form.addEventListener('reset',()=>setTimeout(render,0));
 function route(){const id=location.hash.slice(1);if(/^A\d{2}$/.test(id)){const el=document.getElementById(id);if(el?.hidden){form.reset();setTimeout(()=>{render();el.scrollIntoView()},0)}}}
 window.addEventListener('hashchange',route);render();route();
})();
