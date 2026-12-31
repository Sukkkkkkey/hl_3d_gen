// Initial hand-written rule. Independent uniform perturbations of all ten intervals.
function generate(c,seed=1){
 let V=[],F=[], r=randomStream(seed), x=seq(10,()=>1.2*(r()-.5))
 let pieces=recipe(c,r()<.25)
