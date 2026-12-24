// The shop changes itself by date: the first season still taking orders is shown. MM-DD, last day inclusive.
// `ads` is only a reminder for us. `last` is the final order day for delivery in time (24h film + approval time).
const SEASONS = [
 {id:'valentines', name:"Valentine's Day", until:'02-14', last:'02-12', ads:true, img:'theo_naomi', c:'#27375a', t:'#fdebe6', h:'Your love story, painted into a film', p:"Tell us how you met. We turn it into a narrated storybook film for Valentine's Day.", end:"Happy Valentine's Day"},
 {id:'easter', name:'Easter', until:'easter', last:-2, ads:false, img:'sofa', c:'#5b4a9c', t:'#efeafb', h:'A little film for the people you gather with', p:'Your family, your pets and your spring traditions, painted into a narrated story.', end:'Happy Easter'},
 {id:'mothers', name:"Mother's Day", until:'mothers', last:-2, ads:true, img:'dance', c:'#a63d57', t:'#fdebee', h:"Mom's story, told by you", p:"The things she says, the things she did, the laugh you'd know anywhere. In one painted film.", end:"Happy Mother's Day, Mom"},
 {id:'fathers', name:"Father's Day", until:'fathers', last:-2, ads:true, img:'daniel_grace', c:'#1f4d63', t:'#e5f0f4', h:'Dad, the legend', p:'His hobby, his dog, the story he tells every year. Finally on film.', end:"Happy Father's Day, Dad"},
 {id:'anniversary', name:'Anniversaries and birthdays', until:'09-14', last:null, ads:false, img:'fair', c:'#7a3b1d', t:'#fbeee4', h:'Remember how it started?', p:'Turn your beginning into a painted film for an anniversary, birthday or wedding.', end:'Happy Anniversary'},
 {id:'halloween', name:'Halloween', until:'10-31', last:'10-29', ads:false, img:'fair', c:'#4a2a63', t:'#f1e8f7', h:'Your crew, in a not-too-spooky story', p:'Your people and pets in a cozy Halloween film, costumes included.', end:'Happy Halloween'},
 {id:'thanksgiving', name:'Thanksgiving', until:'11-07', last:null, ads:false, img:'dance', c:'#8a4a12', t:'#fcf0df', h:"Say what you're thankful for", p:'A short film about the people around your table, ready to play before dinner.', end:'Happy Thanksgiving'},
 {id:'christmas', name:'Christmas', until:'12-25', last:'12-22', ads:true, img:'sofa', c:'#1d5038', t:'#e7f2ec', h:'The Christmas story about your family', p:'Your people, your pets, your traditions, painted into a film to open together.', end:'Merry Christmas'},
 {id:'valentines', until:'12-31'}   // Dec 26 on: next year's Valentine's
];
const day = (y, m, d) => new Date(y, m - 1, d);
const nthSunday = (y, m, n) => { const f = day(y, m, 1); return day(y, m, 1 + (7 - f.getDay()) % 7 + 7 * (n - 1)); };
function easter(y) { const a=y%19,b=y/100|0,c=y%100,d=b>>2,e=b%4,g=(8*b+13)/25|0,h=(19*a+b-d-g+15)%30,i=c>>2,k=c%4,l=(32+2*e+2*i-h-k)%7,m=(a+11*h+22*l)/451|0,q=h+l-7*m+114; return day(y, q/31|0, q%31+1); }
const on = (y, s) => ({easter, mothers: y => nthSunday(y, 5, 2), fathers: y => nthSunday(y, 6, 3)}[s] || (y => day(y, +s.slice(0, 2), +s.slice(3))))(y);
const lastDay = (y, s) => { const d = on(y, s.until); return typeof s.last === 'number' ? day(y, d.getMonth() + 1, d.getDate() + s.last) : s.last ? on(y, s.last) : null; };
// moves to the next season as soon as orders for this one close
function seasonFor(now) {
  const y = now.getFullYear(), today = day(y, now.getMonth() + 1, now.getDate());
  let s = SEASONS.find(s => today <= (lastDay(y, s) || on(y, s.until))), yr = y;
  if (!s.name) { s = SEASONS[0]; yr = y + 1; }
  return {...s, last: lastDay(yr, s)};
}
