// Prices in dollars. The real checkout must work these out again on the server.
const LENGTHS = [
 {id:'short', name:'1:30', price:49, text:'About 15 painted scenes. Best for one good story.'},
 {id:'medium', name:'2:00', price:62, text:'About 20 scenes. Room for how you met and who you are now.'},
 {id:'long', name:'3:00', price:85, text:'About 30 scenes. The whole story, with the people and pets in it.', best:true}
];
const EXTRAS = [
 {id:'song', name:'Your own song', price:24, text:'A song about your story over the end credits, plus the MP3.', img:'dance', x:55},
 {id:'book', name:'Your picture book', price:14, text:'Every scene and line as a PDF you can read or print.', img:'tn08', x:40},
 {id:'letter', name:'Your letter', price:9, text:'Your own words, read by the narrator after the last scene.', img:'tn09', x:75},
 {id:'audio', name:'Your story to listen to', price:12, text:'A longer version, told in about five minutes (MP3).', img:'listen', x:50}
];
const BUNDLE = {ids:['song','book','letter'], price:39};
function total(length, extras) {
  const l = LENGTHS.find(x => x.id === length); if (!l) throw Error('unknown length');
  let ids = [...new Set(extras)], sum = l.price;
  if (BUNDLE.ids.every(i => ids.includes(i))) { sum += BUNDLE.price; ids = ids.filter(i => !BUNDLE.ids.includes(i)); }
  for (const i of ids) { const e = EXTRAS.find(x => x.id === i); if (!e) throw Error('unknown extra'); sum += e.price; }
  return sum;
}
