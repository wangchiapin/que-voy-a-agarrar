const {reading}=require('/home/claude/game-kit/bank/gt_compare.js');
for(const w of require('./words.js')){const t=w.t+'。';console.log(w.id,w.t,[...w.t].map((_,i)=>reading(t,i).py).join(' '))}
