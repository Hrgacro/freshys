# Freshy's

Upute za rad na projektu: što je Freshy's, gdje je što u kodu i kako radimo. Uskladi ovu datoteku kad se nešto od ovoga promijeni.

## Što je Freshy's

Freshy's (freshysfoods.com) je stranica i aplikacija o svježoj hrani za pse, iz Osijeka. Sve je u gramima i kalorijama, na hrvatskom i engleskom. Ujedno je studija slučaja u mom portfoliju (Framer).

Tri oblika istog koda:
1. Živa stranica: www.freshysfoods.com (Vercel). Komponenta u načinu `site: "live"`, bez trake "Koncept · prototip".
2. Koncept u portfoliju na Frameru: ista komponenta u načinu `site: "concept"`, s trakom za povratak na portfolio. U Framer projektu postoje i komponente studije slučaja (FreshysStudy, FreshysPlusStudy, FreshysTimer). One nisu u repozitoriju.
3. Aplikacija za Google Play i App Store: omotač (Capacitor 8) oko https://www.freshysfoods.com/?app=1. Promjena na stranici odmah se vidi i u aplikaciji. Novo slanje u trgovine treba samo kad se mijenja mapa `aplikacija/`.

## Što korisnik vidi

- Početna: vaga dnevnih potreba psa (smjernice AAHA 2021).
- Recepti: 342 recepta (12 vlastitih u kodu i 330 u katalogu), s pretragom i filterima. Filtrira se i po sastojcima: što imaš doma i što pas ne smije. Recepti i fotografije su s mydogrecipe.com, uz dopuštenje.
- Stranica recepta:
  - grami i kalorije (USDA SR28, nikad procjena);
  - prijevod redak po redak, a engleski original je jedan dodir dalje;
  - opasni sastojci (npr. luk, češnjak, ksilitol) su označeni.
- Složi obrok: sirovi grami za psa. Uz to idu Popis za kupnju (gdje kupiti) i Plan za tjedan.
- Narudžba: zatvorena (`SHOP = false`), svaki gumb vodi na "Uskoro". Tok narudžbe s računom uživo ostaje u kodu za kasnije.
- Moji ljubimci, to je dashboard:
  - Besplatno: profil ljubimca (364 pasmine) i dnevnik težine, zdravlja i bilješki. Upisi su: početak, težina, izgled tijela, ozljeda, bolest, veterinar, cjepivo, paraziti, lijek, bilješka.
  - Freshy's Plus dodaje: krivulju težine i tempo, obroke, šetnje, lijekove, dane za pamćenje i karton za veterinara. Karton sadrži upute s pregleda, pitanja za idući pregled i sljedeći pregled. Podsjetnici idu u kalendar, a karton se može ispisati ili poslati.
  - Plus ima besplatnu probu od 30 dana. Tko je dashboard koristio prije nego što je Plus postojao, dobio je probu kao zahvalu. Cijena se prikazuje, ali se ništa ne naplaćuje: plaćanje nije otvoreno.
  - Pravila dashboarda:
    - Freshy's nikad ne predlaže dozu lijeka; upisuje se točno ono što je propisao veterinar.
    - Kalorije se računaju iz izvora, nikad se ne nagađaju; za šetnje se ne procjenjuju.
    - Plus ne zamjenjuje veterinara.
- Račun (prijava nije obavezna) i Privatnost (`#/privatnost`).

## Gdje su podaci

- Na uređaju: `localStorage` (npr. `fz-pets`) i IndexedDB za fotografije. Bez kolačića.
- Uz prijavu: Firebase Authentication i Firestore preko REST-a, bez SDK-a. Spremište je u `users/{uid}`, fotografije u `users/{uid}/photos/{id}`. Pravila u Firestoreu: svatko čita i piše samo svoje.
- Katalog recepata, pasmine i ostali podaci su JSON datoteke u `site/fu/assets/`. Ništa se ne učitava s tuđih poslužitelja.

## Kod (GitHub: Hrgacro/freshys)

- `src/FreshysSite.tsx`: cijela stranica, jedna React komponenta (oko 16 000 redaka). To je ujedno Framer code component (`addPropertyControls`).
- `data/catalog.json`: katalog recepata s gramima.
- `build/build.py`: gradi stranicu u `site/`. Adrese `framerusercontent.com` zamijeni s `/fu/`, preuzme slike i podatke koji nedostaju i složi `assets/app.<hash>.js` i `index.html`.
  Pokretanje: `cd build && npm install`, pa `python3 build.py ../src/FreshysSite.tsx ../data/catalog.json ../site`.
- `site/`: gotova stranica. `vercel.json` ima `outputDirectory: "site"` i nema gradnje na Vercelu.
- `aplikacija/`: Capacitor 8 (`com.freshysfoods.app`) i upute u `aplikacija/README.md`. Tekstovi za trgovine su u `aplikacija/trgovine/opis.md`. Slaže se preko GitHub Actions ("Aplikacija Android" i "Aplikacija iPhone"); ključevi su samo u GitHub Secrets.
- Što aplikacija radi drukčije od stranice (u kodu traži `Capacitor`):
  - minutnica u načinu kuhanja je prava obavijest mobitela;
  - zaslon ostaje upaljen dok se kuha;
  - Natrag na Androidu ide stranicu po stranicu;
  - datoteke idu u izbornik za dijeljenje, jer web-prikaz ne zna preuzimati;
  - nema gumba za ispis;
  - bez interneta pokaže stranicu "Nema interneta".
- Domena: www.freshysfoods.com je glavna, a freshysfoods.com preusmjerava na nju. DNS je kod GoDaddyja.

## Kako radimo

- Odgovaraj mi na hrvatskom, kratko.
- Tekst na stranici je na "ti" ("za tvog psa"). Svaki novi tekst piši i na hrvatskom i na engleskom.
- Push na `main` je objava na freshysfoods.com i u aplikaciji. Radi na zasebnoj grani i ne objavljuj dok ne kažem "objavi".
- Prije gradnje novog izgleda pokaži mi slike ili prijedlog. Za dizajn koristi skillove taste-skill, ui-ux-pro-max, frontend-design i impeccable, a za tekst humanizer.
- Ne izmišljaj podatke: grami i kalorije su iz izvora, a za zdravlje i lijekove nema savjeta.
- Fotografije uzimaj samo s dopuštenjem (mydogrecipe.com) ili vlastite. Nikad s Googlea.
- Ključeve i lozinke nikad ne piši u repozitorij.

## Otvoreno od ranije (provjeri sa mnom prije nego što kreneš)

- minutnica na Dynamic Islandu (iPhone);
- vlastite fotografije jela;
- Plus kao ploča za tablet.
