use fst::{IntoStreamer,Streamer};
use rust_stemmers::{Algorithm,Stemmer};
use std::collections::{BTreeSet,BTreeMap};
use std::hint::black_box;
use std::time::Instant;

fn links(w:&str)->&'static [&'static str]{match w{
"children"=>&["child"],
"child"=>&["children"],
"men"=>&["man"],
"man"=>&["men"],
"women"=>&["woman"],
"woman"=>&["women"],
"teeth"=>&["tooth"],
"tooth"=>&["teeth"],
"mice"=>&["mouse"],
"mouse"=>&["mice"],
"geese"=>&["goose"],
"goose"=>&["geese"],
"feet"=>&["foot"],
"foot"=>&["feet"],
"oxen"=>&["ox"],
"ox"=>&["oxen"],
"shelves"=>&["shelf"],
"shelf"=>&["shelves"],
"wolves"=>&["wolf"],
"wolf"=>&["wolves"],
"knives"=>&["knife"],
"knife"=>&["knives"],
"wives"=>&["wife"],
"wife"=>&["wives"],
"lives"=>&["life"],
"life"=>&["lives"],
"halves"=>&["half"],
"half"=>&["halves"],
"elves"=>&["elf"],
"elf"=>&["elves"],
"loaves"=>&["loaf"],
"loaf"=>&["loaves"],
"scarves"=>&["scarf"],
"scarf"=>&["scarves"],
"calves"=>&["calf"],
"calf"=>&["calves"],
"thieves"=>&["thief"],
"thief"=>&["thieves"],
"hooves"=>&["hoof"],
"hoof"=>&["hooves"],
"nuclei"=>&["nucleus"],
"nucleus"=>&["nuclei"],
"fungi"=>&["fungus"],
"fungus"=>&["fungi"],
"cacti"=>&["cactus"],
"cactus"=>&["cacti"],
"syllabi"=>&["syllabus"],
"syllabus"=>&["syllabi"],
"phenomena"=>&["phenomenon"],
"phenomenon"=>&["phenomena"],
"criteria"=>&["criterion"],
"criterion"=>&["criteria"],
"analyses"=>&["analysis"],
"analysis"=>&["analyses"],
"diagnoses"=>&["diagnosis"],
"diagnosis"=>&["diagnoses"],
"theses"=>&["thesis"],
"thesis"=>&["theses"],
"hypotheses"=>&["hypothesis"],
"hypothesis"=>&["hypotheses"],
"matrices"=>&["matrix"],
"matrix"=>&["matrices"],
"vertices"=>&["vertex"],
"vertex"=>&["vertices"],
"parentheses"=>&["parenthesis"],
"parenthesis"=>&["parentheses"],
"crises"=>&["crisis"],
"crisis"=>&["crises"],
"oases"=>&["oasis"],
"oasis"=>&["oases"],
"ran"=>&["run"],
"run"=>&["ran"],
"bought"=>&["buy"],
"buy"=>&["bought"],
"taught"=>&["teach"],
"teach"=>&["taught"],
"caught"=>&["catch"],
"catch"=>&["caught"],
"written"=>&["write"],
"write"=>&["written","wrote"],
"wrote"=>&["write"],
"known"=>&["know"],
"know"=>&["known","knew"],
"knew"=>&["know"],
"eaten"=>&["eat"],
"eat"=>&["eaten","ate"],
"ate"=>&["eat"],
"broken"=>&["break"],
"break"=>&["broken","broke"],
"broke"=>&["break"],
"driven"=>&["drive"],
"drive"=>&["driven","drove"],
"drove"=>&["drive"],
"given"=>&["give"],
"give"=>&["given","gave"],
"gave"=>&["give"],
"sold"=>&["sell"],
"sell"=>&["sold"],
"slept"=>&["sleep"],
"sleep"=>&["slept"],
"done"=>&["do"],
"do"=>&["done"],
"took"=>&["take"],
"take"=>&["took","taken"],
"taken"=>&["take"],
"thrown"=>&["throw"],
"throw"=>&["thrown","threw"],
"threw"=>&["throw"],
"made"=>&["make"],
"make"=>&["made"],
"worn"=>&["wear"],
"wear"=>&["worn","wore"],
"wore"=>&["wear"],
"spoke"=>&["speak"],
"speak"=>&["spoke","spoken"],
"spoken"=>&["speak"],
"grew"=>&["grow"],
"grow"=>&["grew"],
_=>&[]}}
fn key(s:&Stemmer,word:&str,_enabled:bool)->Vec<u8>{
    let st=s.stem(word);
    let mut p=Vec::with_capacity(3+st.len()+1+word.len());
    p.extend_from_slice(b"eng"); p.extend_from_slice(st.as_bytes()); p.push(0); p
}
fn idx(s:&Stemmer,words:&BTreeMap<&str,u64>,enabled:bool)->fst::Set<Vec<u8>>{
    let mut w=Vec::with_capacity(words.len());
    for x in words.keys() {let mut a=key(s,x,enabled);a.extend_from_slice(x.as_bytes());w.push(a); if enabled {for y in links(x) {let mut b=key(s,y,false);b.extend_from_slice(x.as_bytes());w.push(b);}}}
    w.sort_unstable(); w.dedup();fst::Set::from_iter(w).unwrap()
}
fn variants(f:&fst::Set<Vec<u8>>,word:&str,p:Vec<u8>)->BTreeSet<String>{
    let mut words=BTreeSet::new();
    let mut end=p.clone();*end.last_mut().unwrap()=1;
    let mut it=f.range().ge(&p).lt(&end).into_stream();
    while let Some(e)=it.next(){
        if words.len()>=1000 {break}
        let v=std::str::from_utf8(&e[p.len()..]).unwrap();
        if v!=word {words.insert(v.to_owned());}
    }
    words
}
type F=fst::Set<Vec<u8>>;
fn getv(mode:u8,w:&str,s:&Stemmer,k:&F,z:&F)->BTreeSet<String>{
    let mut out=variants(k,w,key(s,w,false));
    if mode==1{for y in links(w){if z.contains(y.as_bytes())&&!out.contains(*y){out.insert(y.to_string());}}}
    out
}
#[inline(never)]
fn lap(mode:u8,s:&Stemmer,k:&F,z:&F,items:&[&str])->f64{
    let start=Instant::now();
    for x in items {black_box(getv(mode,black_box(*x),s,k,z));}
    start.elapsed().as_secs_f64()*1.0e9/items.len() as f64
}
fn median(list:&[f64])->f64{let mut sorted=list.to_vec();sorted.sort_by(f64::total_cmp);sorted[sorted.len()/2]}
fn main(){
 let s=Stemmer::create(Algorithm::English);
 for ds in ["wands","cqadupstack"]{
    let v=std::fs::read_to_string(format!("{ds}.vocab")).unwrap();
    let w:BTreeMap<&str,u64>=v.lines().map(|l|{let(w,c)=l.split_once(' ').unwrap();(w,c.parse().unwrap())}).collect();
    let qs=std::fs::read_to_string(format!("{ds}.queries")).unwrap();
    let q:Vec<_>=qs.lines().collect();
    let old=idx(&s,&w,false); let new=idx(&s,&w,true);
    let z=fst::Set::from_iter(w.keys().map(|x|x.as_bytes())).unwrap();
    println!("{ds}: {} words, {} terms {} table hits, {} -> {} FST bytes",w.len(),q.len(),q.iter().filter(|x|!links(x).is_empty()).count(),old.as_fst().as_bytes().len(),new.as_fst().as_bytes().len());
    let mut n=[0usize,0,0];let mut exp=[0usize;3];let mut weights=[0u64;3];let mut maxv=[0usize;3];
    let mut spill=BTreeSet::new();let mut matches=Vec::new();let mut misses=Vec::new();
    for word in &q{
        let a=getv(0,word,&s,&old,&z);let b=getv(1,word,&s,&old,&z);let c=getv(2,word,&s,&new,&z);
        assert!(a.is_subset(&b)&&b.is_subset(&c));
        for (i,u) in [&a,&b,&c].iter().enumerate(){exp[i]+=u.len();maxv[i]=maxv[i].max(u.len());weights[i]+=u.iter().map(|d|w[d.as_str()]).sum::<u64>();n[i]+=usize::from(**u!=a);}
        if a!=b {matches.push(*word);}else{misses.push(*word);}
        for extra in c.difference(&b) {spill.insert(format!("{word}>{extra}"));}
    }
    println!("changed {:?}, expansions {:?}, max {:?}, doc freq sums {:?}, spill {:?}",n,exp,maxv,weights,spill);
    for term in ["child","children","run","ran","shelf","shelves","these","live"]{
        println!("{} {:?} -> {:?} -> {:?}",term,getv(0,term,&s,&old,&z),getv(1,term,&s,&old,&z),getv(2,term,&s,&new,&z));
    }
    let mut extras=0;let mut total=0;
    for word in w.keys(){
        let a=getv(0,word,&s,&old,&z);let b=getv(1,word,&s,&old,&z);let c=getv(2,word,&s,&new,&z);
        assert!(a.is_subset(&b)&&b.is_subset(&c));
        if b!=c{extras+=1;}
        if a!=b{total+=1;}
    }
    println!("vocab hit {total}, extra words picking up unlisted variants {extras}");
    for (segment,base) in [("query",&q),("affected",&matches),("unaffected",&misses)]{
        let items:Vec<_>=base.iter().copied().cycle().take((48000/base.len()).max(1)*base.len()).collect();
        let mut obs=[vec![],vec![],vec![]];
        for i in 0..21{
            let perm=[[0,1,2],[0,2,1],[1,2,0],[1,0,2],[2,1,0],[2,0,1]][i%6];
            for mode in perm{
                let x=lap(mode,&s,if mode==2{&new}else{&old},&z,&items);
                if i>=3 {obs[mode as usize].push(x);}
            }
        }
        let d=|i:usize|obs[i].iter().zip(&obs[0]).map(|(b,a)|100.*(b/a-1.)).collect::<Vec<_>>();
        println!("{ds} {segment} {} terms, ns medians base {:.2} word {:.2} FST {:.2}, paired changes {:+.2}%, {:+.2}%",base.len(),median(&obs[0]),median(&obs[1]),median(&obs[2]),median(&d(1)),median(&d(2)));
        println!("raw {} {} {:?}",ds,segment,obs);
    }
 }
}
