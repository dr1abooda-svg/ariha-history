const assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm'),{search,normalize,match}=require('./search-core'),{parse,merge}=require('./report');
const c={window:{}};vm.createContext(c);vm.runInContext(fs.readFileSync('catalog-data.js','utf8'),c);vm.runInContext(fs.readFileSync('catalog-index.js','utf8'),c);let {data:d,index}=c.window.ARIHA;const ids=q=>search(q,index).map(r=>r.id).join('|');
assert.equal(index.length,604);assert.equal(d.candidates.length,500);assert.equal(d.claims.length,41);assert.equal(d.sources.length,24);assert.equal(d.archives.length,13);assert.equal(d.families.length,7);assert.equal(d.gaps.length,14);
for(const [a,b] of [['1040','١٠٤٠'],['1040','۱۰۴۰'],['عبد الرحيم','عبدالرحيم'],['عَبْد الرَّحِيم','عبد الرحيم'],['آل المفتي','ال المفتي']]){assert.ok(ids(a),a);assert.equal(ids(a),ids(b),a+" = "+b);}
assert.ok(ids('G01').includes('G01'));assert.ok(ids('آل المفتي').includes('G05'));assert.ok(ids('N017').startsWith('N017'));
assert.equal(search('يوسف بن حسن',index).filter(r=>r.kind==='names'&&r.title==='يوسف · الأب: حسن').length,54);
assert.equal(d.candidates.filter(n=>n.alternativeFather).length,7);assert.equal(d.candidates.filter(n=>n.originalReviewed).length,0);assert.ok(d.candidates.every(n=>n.pageState.includes('تقديري')));
assert.equal(new Set(d.candidates.map(n=>n.key)).size,500);
assert.ok(d.gaps.every(g=>g.refs.split(' ').every(id=>d.sources.some(s=>s.id===id))&&g.claims.split(' ').every(id=>d.claims.some(c=>c[0]===id))));
const header='Gap ID,Result state,Event count,Event name,Index version\n';
const a=parse(header+'G01,no_results,3,ariha_search,3.0\nG02,has_results,5,ariha_search,3.0\nG02,has_results,5,ariha_search,3.0\nG99,no_results,4,ariha_search,3.0\nG03,no_results,4,ariha_search,2.2\nTotal,,99,,\n');
const b=parse(header+'G05,no_results,2,ariha_search,3.0\nG01,no_results,1,ariha_search,3.0\n');
assert.equal(a.total,8);assert.equal(a.zero,3);assert.equal(a.rejected.duplicate,1);assert.equal(a.rejected.excluded,1);assert.equal(a.rejected.invalid,1);
assert.equal(merge(a,b).find(x=>x.id==='G05').current,null);assert.equal(merge(a,b).find(x=>x.id==='G01').delta,2);
assert.throws(()=>parse('Gap ID,Result state,Event count\nG01,no_results,2\n'),/الإصدار/);
assert.equal(parse('Gap ID,Result state,Event count\nG01,no_results,2\n',true).total,2);
assert.ok(fs.readFileSync('operator.html','utf8').includes('noindex'));assert.ok(!fs.readFileSync('operator.html','utf8').match(/metrics\.js|cloudflareinsights|googletagmanager/));
console.log('PASS: dataset counts, 5 normalization pairs, gap links, duplicate name records, field disputes, 7 report checks, no trackers on operator page');
