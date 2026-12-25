"""Pravi svih 10 sajtova + pocetnu. Pokreni: python3 build.py"""
from pathlib import Path
from html import escape as e
import json
ROOT = Path(__file__).parent
BASE = "https://m1xaa.github.io/mihajlo-orlovic/"

# slug, uloga, fontovi (naslov, tekst), boje (pozadina, tekst, polje, tekst polja, akcenat), raspored
S = [
 dict(slug="kosarkas", role="Košarkaška legenda", fonts=("Anton","Barlow"), c=("#fff4e6","#24130b","#e4572e","#fff8ef","#1d3f8f"), lay="split",
  h="Broj 9 koji je pobedio gravitaciju", lead="Mihajlo Orlović, bek šuter KK Leteći Orlovi. Penzionisan u naponu snage, jer protivnici više nisu hteli da izlaze na teren.",
  stats=[("61,4","poena po meču"),("11","titula zaredom"),("0","promašaja koje priznaje")],
  t="Karijera u pet skokova", items=[("2009","Prvi trening","Zakucao sa parkinga. Trener zaplakao, koš poslat na restauraciju."),("2011","Finale Lige Tri Reke","Trojka sa tribina, dok je kupovao kokice. Kokice nisu prosute."),("2014","Utakmica bez lopte","Klub zaboravio loptu. Orlović svejedno postigao 38 poena."),("2017","Povreda","Uganuo je zglob protivniku, pogledom."),("2019","Oproštaj","Dres sa brojem 9 podignut pod krov. Krov podignut zbog dresa.")],
  q=("Čuvao sam ga cele večeri. Mislim da je bio na drugom terenu.","anonimni bek, KK Zarđali Obruč")),
 dict(slug="programer", role="Profesionalni programer", fonts=("Space Grotesk","Inter"), c=("#ffffff","#101010","#b8f5d0","#101010","#0b7a4b"), lay="split",
  h="Kod mu se kompajlira iz poštovanja", lead="Mihajlo Orlović piše softver od svoje četvrte godine. Bagovi se sami prijavljuju, a zatim se izvinjavaju.",
  stats=[("0","bagova u produkciji*"),("14","jezika, dva izmišljena"),("1","tab otvoren u browseru")],
  t="Izabrani projekti", items=[("Rust","OrlOS","Operativni sistem koji se podigne pre nego što pritisneš dugme."),("CSS","centriraj.css","Centrira div iz prvog pokušaja. Naučna zajednica i dalje proverava."),("Git","git izvini","Rešava konflikte u kodu, a u verziji 2.0 i u porodici."),("Bash","petak.sh","Bezbedan deploy petkom u 16:59. Jedini poznati primerak."),("SQL","SELECT mir","Upit koji vraća unutrašnji mir. Radi samo sa indeksom.")],
  q=("Pregledao sam mu pull request. Sada idem na terapiju, ali lepu.","kolega sa susednog stola"), note="*Bagovi su preimenovani u osobine."),
 dict(slug="astronaut", role="Astronaut", fonts=("Unbounded","Figtree"), c=("#141b4d","#eef0ff","#2b3a9b","#ffffff","#ff9e7a"), lay="full",
  h="Bio je na Mesecu. Dvaput, zaboravio je ključeve.", lead="Komandant Mihajlo Orlović, prvi čovek koji je parkirao raketu bočno.",
  stats=[("412","dana u orbiti"),("2","sletanja na Mesec"),("1","kazna za parkiranje")],
  t="Dnevnik misija", items=[("Orao I","Probni let","Planirano: 3 minuta. Ostao 9 dana jer je bio lep pogled."),("Orao II","Mesec","Mali korak za čoveka, a za Mihajla ionako kraći put do prodavnice."),("Orao III","Opet Mesec","Ključevi pronađeni pod kamenom, gde ih svi ostavljaju."),("Orao IV","Mars, skoro","Vratio se sa pola puta. Nije bio siguran za ringlu."),("Orao V","Šetnja","Svemirska šetnja od 11 sati. Pas je bio oduševljen.")],
  q=("Hjuston, nemamo problem. Orlović je tu.","kontrola leta, verovatno")),
 dict(slug="milijarder", role="Tajanstveni milijarder", fonts=("Playfair Display","Lora"), c=("#f3ecf7","#2c1238","#5b2a6e","#fff6fb","#a6366b"), lay="full",
  h="Čovek koji je kupio tišinu, pa je izdaje", lead="O Mihajlu Orloviću se malo zna. Putuje isključivo balonom i nikada nije viđen utorkom.",
  stats=[("7","ostrva, jedno na vikendici"),("1","balon, uvek spreman"),("?","tačan iznos bogatstva")],
  t="Šta se priča", items=[("Balon","Oko sveta za 81 dan","Mogao je za 80, ali je stao na burek."),("Zamak","Soba koju ne nalazi","Zamak ima 214 soba. Jednu traži od 2016."),("Umetnost","Najskuplja prazna slika","Kupio je prazno platno, pa ga vratio jer je bilo prepuno."),("Hrana","Privatni pekar","Pekar ima svog pekara. Lanac se dalje ne istražuje."),("Ljubav","Slomljeno srce","Kažu da još čeka nekoga ko će ga voleti zbog balona.")],
  q=("Ne mogu da potvrdim da postoji. Ali platio mi je ručak.","batler, na odmoru")),
 dict(slug="hirurg", role="Hirurg za plišane mede", fonts=("Fredoka","Nunito"), c=("#fff7f9","#3b2030","#ffc4d6","#3b2030","#b3224f"), lay="split",
  h="Nijedan meda nije izgubljen", lead="Dr plišanih nauka Mihajlo Orlović, svetski autoritet za ispalo oko, rasparano uvo i manjak vate.",
  stats=[("3.208","spasenih meda"),("17 h","najduža operacija dugmeta"),("100%","pacijenata i dalje mekano")],
  t="Čuveni slučajevi", items=[("Brundo","Transplantacija dugmeta","Donor: zimski kaput. Oba pacijenta se osećaju dobro."),("Zeka","Hitno ušivanje uva","Zahvat obavljen u autobusu, između dve stanice."),("Slon","Gubitak vate","Primio četiri jastuka. Sada hrče, ali je srećan."),("Žirafa","Uspravljanje vrata","Prvi zahvat na svetu izveden sa merdevina."),("Patka","Nije bila povređena","Samo je htela da porazgovara. I to se leči.")],
  q=("Grrr.","Brundo, potpuno oporavljen")),
 dict(slug="kuvar", role="Kuvar sa previše zvezdica", fonts=("Yeseva One","Karla"), c=("#fffdf2","#2a1a10","#f6c22d","#2a1a10","#b5261e"), lay="split",
  h="Njegov ajvar ima svoj poštanski broj", lead="Chef Mihajlo Orlović drži restoran Kod Orla: jedan sto, jedna stolica i lista čekanja do 2041.",
  stats=[("29","zvezdica, sam ih lepio"),("1","sto u restoranu"),("2041","prvi slobodan termin")],
  t="Degustacioni meni", items=[("I","Dekonstruisana sarma","Kupus u jednoj sobi, meso u drugoj. Gost ih miri."),("II","Pena od kajmaka","Toliko lagana da je konobar drži na uzici."),("III","Paprika, sećanje","Miris paprike iz 1998. Porcija traje četiri sekunde."),("IV","Burek u tišini","Služi se bez komentara o tome šta je pravi burek."),("V","Palačinka beskonačno","Nema kraj. Molimo rezervišite prevoz.")],
  q=("Plakao sam. Delom zbog luka.","kritičar časopisa Kašika i svet")),
 dict(slug="pisac", role="Književni genije", fonts=("Libre Caslon Display","Libre Caslon Text"), c=("#e8eef0","#12262b","#1f5c63","#f4fbfa","#8f3b1b"), lay="split",
  h="Napisao je roman dok je čekao lift", lead="Mihajlo Orlović, autor 43 romana i jedne vrlo dirljive liste za kupovinu.",
  stats=[("43","romana"),("1","zarez koji ga je proslavio"),("6","nagrada koje je sam osmislio")],
  t="Bibliografija", items=[("2012","Čovek koji je čekao majstora","Ep u tri toma. Majstor se ne pojavljuje."),("2015","Rat i ručak","Kritika ga čitala stojeći, jer nije bilo stolica."),("2018","Sto godina promaje","Porodična saga o jednom otvorenom prozoru."),("2021","Mleko, hleb, jaja","Lista za kupovinu. Prevedena na 19 jezika."),("2024","Bez naslova","Naslov je zaboravio u taksiju.")],
  q=("Pročitao sam prvu rečenicu i dao otkaz.","urednik, sada pčelar")),
 dict(slug="sahista", role="Šahovski velemajstor", fonts=("Bodoni Moda","Work Sans"), c=("#f6f6f2","#161616","#161616","#f6f6f2","#c4152d"), lay="full",
  h="Matirao je protivnika telefonom, dok mu je bio zauzet", lead="Mihajlo Orlović igra šah od rođenja. Prvu partiju je predao samo zato što je bilo vreme za spavanje.",
  stats=[("4.012","rejting, van skale"),("1","potez unapred, ali pravi"),("73","partije istovremeno, žmureći")],
  t="Besmrtne partije", items=[("1. e4","Partija od jednog poteza","Protivnik je pogledao tablu, ustao i upisao pravo."),("Kc7","Konj koji se nije vratio","Žrtvovao konja. Konj danas živi na selu."),("0-0","Rokada u oba smera","Sudije su aplaudirale, pa otvorile pravilnik."),("Dh5","Odbrana promaja","Otvori prozor i čekaj. Radi i protiv kompjutera."),("½-½","Remi sa ogledalom","Jedini dostojan protivnik. Revanš je zakazan.")],
  q=("Šah-mat, rekao je. Ja sam mu samo doneo kafu.","konobar, svetski prvak u drugom pokušaju")),
 dict(slug="dzezer", role="Džez saksofonista", fonts=("Limelight","Josefin Sans"), c=("#0f3b3a","#fdf1dc","#d9483b","#fff6e6","#ffcf70"), lay="full",
  h="Svira note koje još nisu izmišljene", lead="Mihajlo „Orao“ Orlović, saksofon. Solo iz 2013. još traje, publika se smenjuje.",
  stats=[("13","godina traje jedan solo"),("5","ploča, dve potpuno tihe"),("8","komšija, sada u bendu")],
  t="Diskografija", items=[("2010","Plavo u pola tri","Snimljeno u hodniku. Komšija gostuje na zidu, udaraljke."),("2013","Solo","Strana A još nije završena."),("2016","Tišina, uživo","Snimak koncerta na koji je zakasnio."),("2019","Mol za poneti","Tužne balade u praktičnoj kesi."),("2023","Orao i oluja","Duet sa pravom olujom. Oluja je malo žurila.")],
  q=("Ne razumem ništa, ali sam prodao auto i kupio kontrabas.","slušalac iz trećeg reda")),
 dict(slug="istrazivac", role="Istraživač nepoznatog", fonts=("Rubik","Rubik"), c=("#e9f7ff","#0e2a3d","#0b6fa4","#ffffff","#c2410c"), lay="split",
  h="Pronašao je ostrvo. Ostrvo ga nije očekivalo.", lead="Mihajlo Orlović je obišao svih sedam kontinenata i insistira da je video osmi.",
  stats=[("8","kontinenata"),("0","mapa pri sebi"),("1","jeti, i dalje se dopisuju")],
  t="Ekspedicije", items=[("Sever","Pol, malo levo","Severni pol je pomeren tri metra radi boljeg svetla."),("Jug","Pingvin vodič","Dobio je počasno članstvo i ribu."),("Himalaji","Susret sa jetijem","Pristojan, visok, loše kuca poruke."),("Okean","Dno, pešice","Zaustavio se samo da pita za put."),("Kuća","Fioka sa kablovima","Jedina ekspedicija sa koje se vratio bez odgovora.")],
  q=("Izgubljeni smo, rekao sam. On je rekao: ne, rani smo.","nosač kompasa")),
]

def rng(n, f): return "".join(f(i) for i in range(n))
stars = rng(46, lambda i: f'<circle cx="{(i*137)%600}" cy="{(i*89)%420}" r="{1+i%3*.8}" fill="#fff" opacity="{.45+i%4*.15:.2f}"/>')
ART = {
"kosarkas": '''<rect width="600" height="600" fill="#e4572e"/><circle cx="430" cy="180" r="250" fill="#f08a4b"/><path d="M0 470h600v130H0z" fill="#8c2f17"/><path d="M0 470h600v14H0z" fill="#b8431f"/>
<rect x="330" y="60" width="230" height="160" rx="6" fill="#fff8ef"/><rect x="405" y="125" width="80" height="60" fill="none" stroke="#1d3f8f" stroke-width="8"/><path d="M385 212h120" stroke="#1d3f8f" stroke-width="13" stroke-linecap="round"/><path d="M392 218l22 90h62l22-90M418 218l40 90M472 218l-40 90M398 250h94M407 280h76" stroke="#fff" stroke-width="4" fill="none"/>
<g transform="translate(190 330)"><circle r="135" fill="#f59a3c"/><path d="M95-96a135 135 0 0 1-190 191A135 135 0 0 0 95-96z" fill="#cf6a1c"/><path d="M-135 0h270M0-135v270M-95-96c70 60 70 132 0 192M95-96c-70 60-70 132 0 192" fill="none" stroke="#3a170a" stroke-width="7"/></g><ellipse cx="190" cy="520" rx="120" ry="14" fill="#5e1c0c"/>''',
"programer": '''<rect width="600" height="600" fill="#b8f5d0"/><path d="M0 460h600v140H0z" fill="#101010"/><rect x="70" y="90" width="460" height="310" rx="16" fill="#101010"/><rect x="88" y="108" width="424" height="262" rx="6" fill="#fff"/><path d="M260 400h80l14 60H246z" fill="#2b2b2b"/><rect x="200" y="452" width="200" height="14" rx="7" fill="#444"/>
<g font-family="monospace" font-size="21" fill="#101010"><text x="110" y="152">if (mihajlo.kuca()) {</text><text x="138" y="190" fill="#0b7a4b">bagovi.pobegni();</text><text x="138" y="228" fill="#0b7a4b">svet.stani();</text><text x="110" y="266">}</text><text x="110" y="318" fill="#777">// radi. ne diraj.</text></g><rect x="110" y="334" width="13" height="22" fill="#0b7a4b"/><path d="M455 400h62v52a16 16 0 0 1-16 16h-30a16 16 0 0 1-16-16z" fill="#fff"/><path d="M517 412c34 0 34 36 0 36" fill="none" stroke="#fff" stroke-width="9"/>''',
"astronaut": f'''<rect width="600" height="600" fill="#141b4d"/>{stars}<circle cx="470" cy="120" r="66" fill="#ff9e7a"/><path d="M514 71a66 66 0 1 1-93 93 66 66 0 0 0 93-93z" fill="#d96f5c"/><ellipse cx="300" cy="660" rx="460" ry="190" fill="#c9cdf0"/><ellipse cx="130" cy="545" rx="55" ry="13" fill="#9aa0d6"/><ellipse cx="465" cy="530" rx="42" ry="10" fill="#9aa0d6"/>
<g transform="translate(270 300)"><rect x="-88" y="20" width="176" height="150" rx="34" fill="#8e95cc"/><rect x="-70" y="10" width="140" height="160" rx="46" fill="#fff"/><path d="M20 10h4a46 46 0 0 1 46 46v68a46 46 0 0 1-46 46H0c30-40 40-100 20-160z" fill="#d5d8f2"/><rect x="-58" y="150" width="48" height="80" rx="18" fill="#fff"/><rect x="10" y="150" width="48" height="80" rx="18" fill="#d5d8f2"/><path d="M-62 60l-62 50M62 60l70-70" stroke="#fff" stroke-width="38" stroke-linecap="round"/><circle cy="-50" r="86" fill="#fff"/><rect x="-60" y="-94" width="120" height="86" rx="42" fill="#2b3a9b"/><path d="M-42-62c6-16 20-22 38-22" stroke="#fff" stroke-width="9" stroke-linecap="round" fill="none"/><rect x="-30" y="70" width="60" height="36" rx="6" fill="#ff9e7a"/></g>''',
"milijarder": '''<defs><linearGradient id="m" x2="0" y2="1"><stop stop-color="#5b2a6e"/><stop offset="1" stop-color="#e58aa0"/></linearGradient></defs><rect width="600" height="600" fill="url(#m)"/><circle cx="120" cy="380" r="60" fill="#ffd9b8"/><path d="M0 470c120-70 210-60 310-10s200 30 290-30v170H0z" fill="#7d3a72"/><path d="M0 530c140-50 300-20 600-40v110H0z" fill="#43194f"/>
<path d="M210 200a130 130 0 0 1 260 0c0 80-60 120-90 170h-80c-30-50-90-90-90-170z" fill="#fff0e2"/><path d="M340 70c-70 20-80 210-20 300h40c60-90 50-280-20-300z" fill="#a6366b"/><path d="M340 70a130 130 0 0 1 130 130c0 80-60 120-90 170h-20c60-90 50-280-20-300z" fill="#2c1238" opacity=".22"/><path d="M302 370l12 62M378 370l-12 62" stroke="#2c1238" stroke-width="4"/><path d="M306 430h68l-8 52h-52z" fill="#8a5232"/><path d="M302 426h76v11h-76z" fill="#5d321c"/><path d="M328 426v-20h24v20z" fill="#1b0a22"/><path d="M320 406h40M330 404v-24h20v24z" stroke="#1b0a22" stroke-width="5" fill="#1b0a22"/><path d="M60 170h110a26 26 0 0 0-30-34 38 38 0 0 0-68 8 14 14 0 0 0-12 26z" fill="#fff" opacity=".7"/>''',
"hirurg": '''<rect width="600" height="600" fill="#ffc4d6"/><circle cx="300" cy="300" r="250" fill="#ffe3ec"/><path d="M110 600c0-130 80-190 190-190s190 60 190 190z" fill="#a86a3d"/><circle cx="175" cy="155" r="62" fill="#a86a3d"/><circle cx="425" cy="155" r="62" fill="#8a5230"/><circle cx="175" cy="155" r="34" fill="#e9b98d"/><circle cx="425" cy="155" r="34" fill="#d9a377"/><circle cx="300" cy="270" r="165" fill="#a86a3d"/><path d="M385 129a165 165 0 0 1-40 300c60-90 80-200 40-300z" fill="#8a5230"/><ellipse cx="300" cy="325" rx="78" ry="60" fill="#e9b98d"/><ellipse cx="300" cy="298" rx="26" ry="18" fill="#3b2030"/><path d="M300 316v20c0 20-32 20-36 4M300 336c0 20 32 20 36 4" stroke="#3b2030" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="235" cy="240" r="17" fill="#3b2030"/><circle cx="365" cy="240" r="25" fill="#b3224f"/><g fill="#fff"><circle cx="357" cy="232" r="4"/><circle cx="373" cy="232" r="4"/><circle cx="357" cy="248" r="4"/><circle cx="373" cy="248" r="4"/></g><g transform="rotate(-28 220 160)"><rect x="165" y="142" width="110" height="36" rx="18" fill="#fff"/><rect x="202" y="142" width="36" height="36" fill="#ffd9e5"/></g><path d="M225 420c0 90 150 90 150 0" stroke="#3b2030" stroke-width="10" fill="none"/><path d="M300 488v34" stroke="#3b2030" stroke-width="10"/><circle cx="300" cy="540" r="25" fill="#dfe6ea" stroke="#3b2030" stroke-width="8"/>''',
"kuvar": '''<rect width="600" height="600" fill="#f6c22d"/><path d="M0 430h600v170H0z" fill="#b5261e"/><path d="M0 430h600v16H0z" fill="#d8443a"/><ellipse cx="300" cy="485" rx="235" ry="46" fill="#7d150f"/><ellipse cx="300" cy="462" rx="235" ry="46" fill="#fff"/><ellipse cx="300" cy="457" rx="165" ry="28" fill="#ece6d6"/><path d="M180 452c-30-130 40-230 130-230s150 100 110 230c-60 24-180 24-240 0z" fill="#d42b20"/><path d="M345 228c60 30 100 120 75 224-30 12-70 17-110 18 60-60 70-170 35-242z" fill="#9c1812"/><path d="M225 290c-18 40-20 80-12 120" stroke="#ff9a86" stroke-width="16" stroke-linecap="round" fill="none"/><path d="M306 230c-8-50 10-80 46-96" stroke="#3f7a2a" stroke-width="22" stroke-linecap="round" fill="none"/><path d="M250 234c30-26 90-26 120 0-30 20-90 20-120 0z" fill="#4f9434"/><g fill="#fff8d6"><path id="z" d="M90 90l13 28 31 4-23 21 6 31-27-15-27 15 6-31-23-21 31-4z"/><use href="#z" x="400" y="20"/><use href="#z" x="60" y="130"/><use href="#z" x="430" y="180"/><use href="#z" x="130" y="-40"/></g>''',
"pisac": '''<rect width="600" height="600" fill="#1f5c63"/><circle cx="420" cy="170" r="200" fill="#2d7a80"/><path d="M0 480h600v120H0z" fill="#5a2a17"/><path d="M0 480h600v14H0z" fill="#8f3b1b"/><path d="M190 80h220v220H190z" fill="#fdfaf0"/><g stroke="#9db0b0" stroke-width="6"><path d="M215 120h170M215 148h150M215 176h165M215 204h90"/></g><rect x="140" y="270" width="320" height="38" rx="19" fill="#12262b"/><circle cx="135" cy="289" r="24" fill="#c9674a"/><circle cx="465" cy="289" r="24" fill="#8f3b1b"/><path d="M160 308h280l60 172H100z" fill="#e9dcc3"/><path d="M400 308h40l60 172h-70z" fill="#c4b392"/><g fill="#12262b">'''+rng(27,lambda i:f'<circle cx="{170+(i%9)*32+(i//9)*2}" cy="{355+(i//9)*36}" r="12"/>')+'''</g><rect x="210" y="452" width="180" height="14" rx="7" fill="#12262b"/>''',
"sahista": '''<rect width="600" height="600" fill="#161616"/><circle cx="380" cy="230" r="200" fill="#c4152d"/>'''+rng(24,lambda i:f'<path d="M{(i%8)*75} {450+(i//8)*50}h75v50h-75z" fill="{"#f6f6f2" if (i%8+i//8)%2 else "#3a3a3a"}"/>')+'''<path d="M190 500h230l-22-50H212z" fill="#fff"/><path d="M224 450c0-90 70-110 70-170-34 14-54 34-92 34-22 0-34-24-22-42l62-86c10-40 40-62 70-72l8-34 30 38c70 30 90 110 78 190-8 52-30 90-26 142z" fill="#fff"/><path d="M350 118c70 30 90 110 78 190-8 52-30 90-26 142h-60c0-90 60-190 8-332z" fill="#c9c9c2"/><circle cx="276" cy="200" r="10" fill="#161616"/><path d="M398 450l22 50H330l10-50z" fill="#c9c9c2"/>''',
"dzezer": '''<rect width="600" height="600" fill="#0f3b3a"/><path d="M300-40L60 600h480z" fill="#1d5b57"/><path d="M300-40L170 600h260z" fill="#2c7a72"/><ellipse cx="300" cy="545" rx="240" ry="40" fill="#d9483b"/><path d="M215 105c50-24 88-6 92 40l16 250c4 60 80 60 84 4l6-90" fill="none" stroke="#e9a93a" stroke-width="42" stroke-linecap="round"/><path d="M225 110c40-16 66-2 70 36l16 250" fill="none" stroke="#ffe09a" stroke-width="9" stroke-linecap="round"/><path d="M360 320c40-10 70-40 84-80l66 40c-14 70-50 110-104 124z" fill="#ffcf70"/><ellipse cx="478" cy="260" rx="40" ry="16" transform="rotate(31 478 260)" fill="#8a5a12"/><path d="M165 122l58-22" stroke="#111" stroke-width="24" stroke-linecap="round"/><g fill="#fff3d0" stroke="#a8701a" stroke-width="5"><circle cx="309" cy="190" r="15"/><circle cx="312" cy="238" r="15"/><circle cx="316" cy="286" r="15"/><circle cx="320" cy="334" r="15"/></g><g fill="#fdf1dc"><ellipse cx="110" cy="280" rx="22" ry="16"/><path d="M124 280v-90h8v90zM124 190c30 6 36 26 30 46-4-16-14-22-30-24z"/><ellipse cx="480" cy="150" rx="20" ry="14"/><path d="M493 150V70h7v80zM493 70c26 6 32 22 27 40-4-14-12-19-27-21z"/></g>''',
"istrazivac": '''<rect width="600" height="600" fill="#0b6fa4"/><circle cx="440" cy="150" r="70" fill="#ffd27a"/><path d="M0 400L170 160l110 150 90-110 230 230v170H0z" fill="#5fa9cc"/><path d="M170 160l-62 88 40-14 26 26 30-24 24 16z" fill="#fff"/><path d="M370 200l-40 50 34-6 24 22 26-20z" fill="#fff"/><path d="M0 440c150-50 380-40 600 10v150H0z" fill="#f1fbff"/><path d="M350 452c100-10 180-4 250 14v134H300z" fill="#c8e6f3"/><path d="M250 470L330 340l90 130z" fill="#e2571c"/><path d="M330 340l90 130h-60z" fill="#a83a0c"/><path d="M330 470l0-64 28 64z" fill="#3a1505"/><path d="M160 500V300" stroke="#5a3214" stroke-width="9"/><path d="M164 304h96l-22 28 22 28h-96z" fill="#c2410c"/><text x="178" y="341" font-family="Rubik,sans-serif" font-weight="700" font-size="24" fill="#fff">M. O.</text><g fill="#a9d3e6"><ellipse cx="90" cy="550" rx="17" ry="8"/><ellipse cx="135" cy="532" rx="15" ry="7"/><ellipse cx="185" cy="545" rx="14" ry="6"/><ellipse cx="228" cy="522" rx="12" ry="5"/></g>''',
}

CSS = '''*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 var(--fb),sans-serif;overflow-x:hidden}
h1,h2,h3{font-family:var(--fh),serif;line-height:1.1;margin:0;text-wrap:balance;overflow-wrap:break-word}h1{font-size:clamp(32px,4.6vw,52px)}h2{font-size:clamp(26px,3.4vw,38px);margin-bottom:28px}h3{font-size:20px}p{margin:0;max-width:65ch}
.band{padding:clamp(32px,5vw,72px) max(5vw,18px)}.in{max-width:1180px;margin:auto}a{color:inherit}a:focus-visible{outline:3px solid var(--ac);outline-offset:3px}
nav{display:flex;flex-wrap:wrap;gap:4px 24px;align-items:center;padding:10px max(5vw,18px);background:var(--bg)}nav b{margin-right:auto;font-family:var(--fh),serif;font-size:19px;font-weight:400}nav a{padding:10px 0;font-size:15px}nav b a{display:block;font-size:inherit;text-decoration:none}
.hero svg{display:block;width:100%;height:100%}.copy p{margin-top:18px;font-size:19px}.role{display:block;font:600 17px/1.4 var(--fb),sans-serif;margin-bottom:14px}
.split{display:grid;grid-template-columns:1fr 1fr;background:var(--f);color:var(--ft)}.split .copy{padding:clamp(28px,5vw,72px) max(5vw,18px);align-self:center}.split .art{height:min(78vh,640px)}
.full{position:relative;background:var(--f);color:var(--ft);display:grid;grid-template-columns:5fr 6fr;min-height:min(82vh,680px)}.full .art{order:-1;height:100%}.full .copy{padding:clamp(28px,5vw,80px) max(5vw,18px);align-self:end}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.stats b{display:block;font:400 clamp(34px,6vw,72px)/1 var(--fh),serif;color:var(--ac)}
ol{list-style:none;margin:0;padding:0}li{display:grid;grid-template-columns:130px 1fr 1.5fr;gap:6px 28px;padding:20px 0;border-top:1px solid color-mix(in srgb,var(--ink) 25%,transparent);align-items:baseline}li span{color:var(--ac);font-weight:700}
.quote{background:var(--f);color:var(--ft)}blockquote{margin:0;font:400 clamp(24px,3.6vw,42px)/1.25 var(--fh),serif;max-width:24em}cite{display:block;margin-top:18px;font:16px var(--fb),sans-serif}
footer{font-size:15px}footer p+p{margin-top:10px}footer a{display:inline-block;padding:8px 0}.all{max-width:none}.all a{margin-right:20px}
@media(max-width:700px){.split,.full{grid-template-columns:1fr;min-height:0}.split .art,.full .art{order:-1;height:300px}li{grid-template-columns:1fr}.stats{gap:14px}.stats div{font-size:14px;line-height:1.35}}'''
DISC = "Ovo je parodija inspirisana serijom „Kako sam upoznao vašu majku“. Dostignuća, klubovi, nagrade i citati su izmišljeni."

def seo(title, desc, slug):
    url = BASE + (slug + "/" if slug else "")
    img = BASE + "og/" + (slug or "pocetna") + ".png"
    site = {"@type": "WebSite", "@id": BASE + "#sajt", "url": BASE, "name": "Mihajlo Orlović", "alternateName": ["Mihajlo Orlovic", "Михајло Орловић"], "inLanguage": "sr-Latn"}
    page = {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": "sr-Latn", "genre": "Parodija", "image": img, "isPartOf": {"@id": BASE + "#sajt"},
            "about": {"@type": "Person", "name": "Mihajlo Orlović", "alternateName": ["Mihajlo Orlovic", "Михајло Орловић"]}}
    graph = [site, page]
    if slug:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Mihajlo Orlović", "item": BASE}, {"@type": "ListItem", "position": 2, "name": title.split(" | ")[1], "item": url}]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("<", "\\u003c")
    og = {"og:type": "website", "og:site_name": "Mihajlo Orlović", "og:locale": "sr_RS", "og:title": title, "og:description": desc, "og:url": url, "og:image": img, "og:image:width": "1200", "og:image:height": "630"}
    return (f'<link rel="canonical" href="{url}"><meta name="author" content="Mihajlo Orlović"><meta name="robots" content="max-image-preview:large">'
            + "".join(f'<meta property="{k}" content="{e(v)}">' for k, v in og.items())
            + f'<meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{ld}</script>')

def head(title, desc, fonts, c, slug=""):
    bg, ink, f, ft, ac = c
    fam = "&".join("family=" + x.replace(" ", "+") + (":wght@400;600;700" if x in ("Barlow","Inter","Figtree","Nunito","Karla","Work Sans","Josefin Sans","Rubik","Lora","Space Grotesk") else "") for x in dict.fromkeys(fonts))
    return f'''<!DOCTYPE html>
<html lang="sr-Latn"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
{seo(title, desc, slug)}
<link rel="icon" href="{BASE}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?{e(fam)}&amp;display=swap">
<style>:root{{--bg:{bg};--ink:{ink};--f:{f};--ft:{ft};--ac:{ac};--fh:"{fonts[0]}";--fb:"{fonts[1]}"}}
{CSS}'''

def svg(s, label=True):
    a = f'role="img" aria-label="Ilustracija: {e(s["role"])}"' if label else 'aria-hidden="true"'
    return f'<svg viewBox="0 0 600 600" preserveAspectRatio="xMidYMid slice" {a}>{ART[s["slug"]]}</svg>'

for i, s in enumerate(S):
    n = S[(i+1) % len(S)]
    stats = "".join(f"<div><b>{e(a)}</b>{e(b)}</div>" for a, b in s["stats"])
    items = "".join(f"<li><span>{e(a)}</span><h3>{e(b)}</h3><p>{e(c)}</p></li>" for a, b, c in s["items"])
    others = "".join(f'<a href="../{o["slug"]}/">{e(o["role"])}</a>' for o in S if o is not s)
    note = f"<p>{e(s['note'])}</p>" if "note" in s else ""
    html = head(f"Mihajlo Orlović | {s['role']}", (s["lead"] if "Mihajl" in s["lead"] else "Mihajlo Orlović: " + s["lead"]) + " (Parodija)", s["fonts"], s["c"], s["slug"]) + f'''</style></head><body>
<nav><b><a href="../">Mihajlo Orlović</a></b><a href="#prica">{e(s["t"])}</a><a href="#citat">Rekli su</a></nav>
<main><header class="hero {s["lay"]}"><div class="copy"><h1><span class="role">Mihajlo Orlović, {e(s["role"][0].lower() + s["role"][1:])}</span>{e(s["h"])}</h1><p>{e(s["lead"])}</p></div><div class="art">{svg(s)}</div></header>
<section class="band"><div class="in stats">{stats}</div></section>
<section class="band" id="prica" style="padding-top:0"><div class="in"><h2>{e(s["t"])}</h2><ol>{items}</ol></div></section>
<section class="band quote" id="citat"><div class="in"><blockquote>„{e(s["q"][0])}“<cite>{e(s["q"][1])}</cite></blockquote></div></section></main>
<footer class="band"><div class="in">{note}<p>{DISC}</p><p><a href="../{n["slug"]}/">Sledeći Mihajlo: {e(n["role"].lower())}</a></p><p class="all"><a href="../">Svi životi Mihajla Orlovića</a>{others}</p></div></footer>
</body></html>'''
    d = ROOT / s["slug"]; d.mkdir(exist_ok=True); (d / "index.html").write_text(html, encoding="utf-8")

cards = "".join(f'<a href="{s["slug"]}/">{svg(s, False)}<b>{e(s["role"])}</b></a>' for s in S)
(ROOT / "index.html").write_text(head("Mihajlo Orlović | Zvanična parodija u deset života", "Mihajlo Orlović (Mihajlo Orlovic, Михајло Орловић): košarkaš, programer, astronaut, milijarder i još šest života. Parodija u stilu Lorenca fon Materhorna.", ("Anton","Barlow"), ("#ffffff","#141414","#141414","#ffffff","#e4572e")) + f'''
.g{{display:grid;grid-template-columns:repeat(5,1fr);gap:28px 16px;margin-top:36px}}.g a{{text-decoration:none;line-height:1.3}}.g svg{{display:block;width:100%;aspect-ratio:4/5;margin-bottom:10px}}.g a:hover b{{text-decoration:underline}}@media(max-width:900px){{.g{{grid-template-columns:1fr 1fr}}}}</style></head><body>
<main class="band"><div class="in"><h1>Mihajlo Orlović</h1><p style="margin-top:12px">Jedan čovek, deset karijera, nijedna slobodna subota.</p><p>Košarkaš, programer, astronaut, pa još sedam. Pišu ga i kao Mihajlo Orlovic i Михајло Орловић, ali se odaziva samo na aplauz.</p><div class="g">{cards}</div></div></main><footer class="band"><div class="in"><p>{DISC}</p></div></footer></body></html>''', encoding="utf-8")
(ROOT / ".nojekyll").touch()
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}{p}</loc></url>\n" for p in [""] + [s["slug"] + "/" for s in S]) + "</urlset>\n", encoding="utf-8")
(ROOT / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#e4572e"/><path d="M12 48V16h9l11 16 11-16h9v32h-9V31L32 46 21 31v17z" fill="#fff"/></svg>')
