use rust_stemmers::{Algorithm, Stemmer};
fn main() {
    let fr = Stemmer::create(Algorithm::French);
    for (a,b) in [("chevaux","cheval"),("travaux","travail"), ("yeux", "oeil"), ("yeux","œil"), ("vitraux","vitrail"), ("baux","bail"), ("cailloux","caillou"), ("animaux","animal"), ("vaut","valoir"), ("pris","prendre"), ("achetées","acheter"), ("achetées","achete"), ("allait","aller"), ("étaient","être"), ("etait","etre"), ("sommes","etre"), ("suis","suivre"), ("suis","etre")] {
        let (x,y) = (fr.stem(a),fr.stem(b));
        println!("{a} → {x}, {b} → {y}, même racine = {}", x==y);
    }
}
