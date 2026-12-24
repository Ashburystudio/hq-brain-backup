// node test_seasons.js : every day has a season, and the 2027 holiday dates are right
const vm=require('vm'),fs=require('fs'),assert=require('assert');const c=vm.createContext({Date});vm.runInContext(fs.readFileSync(__dirname+'/seasons.js','utf8')+';this.f=seasonFor;this.on=on',c);
const d=x=>x.toDateString();assert.equal(d(c.on(2027,'easter')),'Sun Mar 28 2027');assert.equal(d(c.on(2027,'mothers')),'Sun May 09 2027');assert.equal(d(c.on(2027,'fathers')),'Sun Jun 20 2027');
let prev='',log=[];for(let t=new Date(2026,11,23);t<new Date(2029,0,1);t.setDate(t.getDate()+1)){const s=c.f(new Date(t));assert(s.name&&s.h);if(s.id!==prev&&t.getFullYear()<2028)log.push(d(t)+' '+s.id+(s.last?', order by '+d(s.last):''));prev=s.id}
assert.equal(c.f(new Date(2027,1,12)).id,'valentines');assert.equal(c.f(new Date(2027,1,13)).id,'easter');console.log(log.join('\n')+'\nOK');
