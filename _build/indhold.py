# -*- coding: utf-8 -*-
"""Langt redaktionelt indhold. Adskilt fra skabelonlaget, så tekst kan rettes
uden at røre koden."""

from skabelon import e, kr, gb_tekst

# ============================================================================
#  BILLIGSTE MOBILABONNEMENT — hovedsiden
# ============================================================================

def billigste_brodtekst(d):
    """d = dict med afledte tal fra data."""
    return f"""
<section class="sektion baand-smal artikel">

<div class="udtag">
<p><strong>Kort svar:</strong> {d['kort_svar_billigste']}</p>
</div>

<h2>Sådan finder du det billigste mobilabonnement, der passer til dig</h2>

<p>Det billigste abonnement på markedet er sjældent det billigste abonnement <em>for dig</em>.
Vælger du for lidt data, betaler du for overforbrug eller står uden internet den 27. i
måneden. Vælger du for meget, betaler du hver måned for gigabyte, du aldrig rører. Her er
den rækkefølge, jeg anbefaler at gøre det i.</p>

<ol class="trin">
<li><strong>Find dit faktiske dataforbrug</strong>
På iPhone: Indstillinger → Mobildata. På Android: Indstillinger → Netværk og internet →
Dataforbrug. Kig på de <em>seneste tre måneder</em>, ikke den seneste uge, og notér det
højeste tal. Læg 20 procent til som buffer. Det er dit reelle behov, og for de fleste
danskere er tallet meget lavere, end de tror.</li>

<li><strong>Tjek dækningen på din adresse</strong>
Alle tre netværksejere har dækningskort på deres hjemmesider. Tjek din bopæl, din
arbejdsplads og din pendlerrute. Bor du centralt i en større by, kan du reelt vælge frit.
Bor du på landet, i et sommerhusområde eller ved kysten, kan forskellen mellem nettene
være stor, og så bør dækning veje tungere end de 30 kr., du kan spare.</li>

<li><strong>Sammenlign på pris pr. GB — ikke på månedspris</strong>
Et abonnement til 79 kr. med 5 GB koster 15,80 kr. pr. GB. Et abonnement til 129 kr. med
50 GB koster 2,58 kr. pr. GB. Det dyreste abonnement er altså seks gange billigere pr.
gigabyte. Mine tabeller viser tallet direkte, så du kan sortere efter det.</li>

<li><strong>Læs det med småt om kampagneprisen</strong>
Rigtig mange lave priser gælder i seks måneder, hvorefter prisen stiger. Det er ikke
nødvendigvis en dårlig aftale — men det er en aftale, du skal sætte en kalenderpåmindelse
på. Se altid, hvad prisen bliver <em>efter</em> kampagnen, og gang op over tolv måneder.</li>

<li><strong>Bestil og lad dem flytte nummeret</strong>
Du skal ikke opsige noget selv. Den nye udbyder henter dit nummer fra den gamle, typisk
inden for et par hverdage, og du har normalt højst få minutters afbrydelse. Din gamle
aftale lukkes automatisk.</li>
</ol>

<div class="tip">
<h3>Det ene råd der sparer flest penge</h3>
<p>Slå datastop til i din udbyders app, så snart abonnementet er oprettet. Uden datastop
kan overforbrug koste flere hundrede kroner på en enkelt regning, særligt hvis telefonen
bruges som hotspot. Med datastop kan regningen ganske enkelt ikke løbe løbsk. Det tager
under et minut at aktivere, og mange glemmer det.</p>
</div>

<h2>Samme net, lavere pris</h2>

<p>Der er tre mobilnet i Danmark: TDC NET, TN-Network (Telenor og Norlys) og 3. Alle selskaber i
sammenligningen bruger et af dem, så et billigt abonnement kan køre på de samme master som et dyrt.
Derfor er første skridt at finde ud af, hvilke net der dækker hos dig, og så tage det billigste
abonnement på et af dem. Hvilket selskab der bruger hvilket net, står under
<a href="/netvaerk/">mobilnet i Danmark</a>, og dækningen på din adresse kan du slå op på
<a href="/daekningskort/">dækningskortet</a>.</p>

<h2>De skjulte omkostninger, folk overser</h2>

<h3>Oprettelsesgebyr</h3>
<p>De fleste danske selskaber er gået væk fra oprettelsesgebyr, men det findes stadig, og
det kan løbe op i et par hundrede kroner. Et gebyr betyder ikke automatisk, at aftalen er
dårlig — regn det ud over den periode, du forventer at blive: 199 kr. i oprettelse svarer
til godt 16 kr. om måneden på et år, og det æder en billig pris hurtigt op, hvis du
alligevel skifter igen efter et halvt år.</p>

<h3>Prisstigning efter kampagne</h3>
<p>Det er den dyreste fælde på markedet. Et abonnement, der annonceres til 49 kr., kan
koste 149 kr. fra måned syv. Over tolv måneder betaler du så i gennemsnit 99 kr. — ikke 49.
Mine tabeller viser normalprisen, hvor den findes, men tjek altid vilkårene på
udbyderens side før bestilling.</p>

<h3>Overforbrug af data</h3>
<p>Uden datastop koster ekstra data typisk et fast beløb pr. påbegyndt enhed, og det kan
blive dyrt overraskende hurtigt. Slå datastop til. Har du børn på abonnementet, er det ikke
til diskussion.</p>

<h2>Når du har fundet det billigste</h2>

<p>Du skal ikke selv opsige dit gamle abonnement. Bestil hos det nye selskab, oplys dit nummer, så
flytter de det for dig. Hele forløbet står i guiden til at
<a href="/guides/skift-mobilselskab/">skifte mobilselskab</a>. Er det billigste ikke det rigtige for
dig, fordi du har brug for et bestemt net, mere EU-data eller streaming, så se
<a href="/bedste-mobilabonnement/">bedste mobilabonnement efter behov</a>.</p>

<h2>Min metode</h2>

<p>Jeg mener, at en sammenligningsside kun er noget værd, hvis man kan se, hvordan tallene
er fremkommet. Derfor lægger jeg metoden åbent frem.</p>

<ul>
<li><strong>Datagrundlag.</strong> Priserne hentes automatisk fra udbydernes egne datafeeds
to gange i døgnet. Vilkår som fair use og kundeservice kontrollerer jeg selv på selskabernes
sider. Jeg regner på hele året, så både intropris og normalpris tæller med.</li>
<li><strong>Sortering.</strong> Prislisten sorteres efter prisen i snit over de første
12 måneder, hvor intropris, normalpris og oprettelse er regnet med. Provision påvirker ikke
rækkefølgen, og udbydere kan ikke købe sig til en placering.</li>
<li><strong>Pris pr. GB</strong> beregnes som månedspris divideret med inkluderet
datamængde. Abonnementer med fri data indgår ikke i den beregning, da tallet ikke er
meningsfuldt.</li>
<li><strong>Hvad jeg ikke gør.</strong> Jeg tester ikke hastigheder selv. Til dækning og
hastighed henviser jeg til netværksejernes egne dækningskort og til uafhængige målinger,
fordi de bygger på langt større datamængder, end jeg kan producere.</li>
<li><strong>Fejl.</strong> Finder du en pris, der ikke stemmer, så skriv til mig. Jeg retter
og noterer datoen.</li>
</ul>

<p>Læs mere om <a href="/metode/">metoden bag mine anbefalinger</a> og om
<a href="/saadan-tjener-vi-penge/">hvordan jeg tjener penge</a>.</p>

</section>
"""


# ============================================================================
#  FRI DATA
# ============================================================================

def fridata_brodtekst(d):
    return f"""
<section class="sektion baand-smal artikel">

<div class="udtag">
<p><strong>Kort svar:</strong> {d['fri_kort_svar']}</p>
</div>

[[tabel_fri_foerste_aar]]

<h2>Fri data i Danmark, loft i EU</h2>
<p>Fri data gælder kun i Danmark. Så snart du krydser grænsen, gælder det loft, der står i
kolonnen EU-data i tabellen ovenfor. Tallet kommer fra selskabernes egne prisfeeds og er den
mængde, du kan bruge i EU og EØS uden ekstra betaling.</p>
<p>Rejser du flere gange om året, er EU-loftet lige så vigtigt som prisen. To abonnementer med
fri data kan ligge tæt i pris og alligevel have vidt forskellig EU-data. Hvad der sker, når
EU-data er brugt op, står i selskabets vilkår og ikke i mine data, så tjek det, før du rejser.
Reglerne for roaming og for lande uden for EU står i
<a href="/guides/mobilabonnement-i-udlandet/">guiden til mobilabonnement i udlandet</a>.</p>

[[fri_merpris]]

<h2>Har du brug for fri data?</h2>

<p>Tag dit højeste dataforbrug de seneste seks måneder, og læg 30 procent til. Er tallet
under {d['fri_bev']} GB, findes der i dag et abonnement med fast datamængde, som er billigere end
det billigste med fri data. Forbruget står i telefonens indstillinger under mobildata og i dit
selskabs app.</p>

<p>Fri data er det rigtige valg i fire situationer:</p>

<ul>
<li><strong>Du har ikke fast internet derhjemme.</strong> Er mobilen husstandens eneste
forbindelse, kommer du ikke uden om det.</li>
<li><strong>Du deler forbindelsen hver dag.</strong> Hotspot til computer og tablet bruger langt
mere data end telefonen selv.</li>
<li><strong>Du ser video uden for wi-fi hver dag.</strong> Video er det eneste, der for alvor
bruger data. Se tabellen længere nede.</li>
<li><strong>Dit forbrug svinger meget.</strong> Har du måneder med lavt forbrug og måneder langt
over din pakke, slipper du for at købe ekstra data.</li>
</ul>

[[gruppe_prisudvikling_fri]]

<h2>Hvad bruger man egentlig data på?</h2>

<p>Det er svært at vurdere sit behov uden at vide, hvad tingene koster. Her er
tommelfingertal for typisk forbrug pr. time. De svinger med kvalitet og app, men giver
et brugbart udgangspunkt.</p>

<table>
<thead><tr><th>Aktivitet</th><th>Cirka forbrug</th><th>10 GB rækker til</th></tr></thead>
<tbody>
<tr><td>Musikstreaming</td><td>ca. 70–150 MB pr. time</td><td>ca. 80–140 timer</td></tr>
<tr><td>Sociale medier</td><td>ca. 100–350 MB pr. time</td><td>ca. 30–100 timer</td></tr>
<tr><td>Video i standardkvalitet</td><td>ca. 0,7–1 GB pr. time</td><td>ca. 10–14 timer</td></tr>
<tr><td>Video i HD</td><td>ca. 2–3 GB pr. time</td><td>ca. 3–5 timer</td></tr>
<tr><td>Videoopkald</td><td>ca. 0,5–1,5 GB pr. time</td><td>ca. 7–20 timer</td></tr>
<tr><td>Navigation og kort</td><td>ca. 5–20 MB pr. time</td><td>meget længe</td></tr>
</tbody>
</table>

<p>Video afgør regnestykket. Resten fylder så lidt, at spørgsmålet om fri data reelt kun er,
hvor mange timers video du ser uden for wi-fi.</p>

<div class="advarsel">
<p><strong>Et konkret sparetip:</strong> Slå automatisk afspilning af video fra i dine
sociale medier, og sæt streamingtjenester til kun at hente i høj kvalitet på wi-fi. Det sænker
forbruget og kan rykke dig ned i en billigere abonnementskategori.</p>
</div>

</section>
"""


# ============================================================================
#  GUIDES
# ============================================================================

GUIDE_SKIFT = """
<section class="sektion baand-smal artikel">

<div class="udtag">
<p><strong>Kort svar:</strong> Du skifter mobilselskab ved at bestille hos den nye udbyder
og oplyse dit nuværende nummer. Den nye udbyder klarer resten. Du skal ikke opsige noget
selv, du beholder dit nummer, og afbrydelsen varer typisk få minutter. Hele processen tager
normalt 1–5 hverdage.</p>
</div>

<h2>Derfor er det nemmere, end du tror</h2>

<p>Nummerportering er en rettighed i Danmark, og udbyderne er forpligtet til at hjælpe dig
med at flytte. Det betyder i praksis, at det selskab, du forlader, ikke kan forhindre eller
forsinke skiftet, og at du ikke skal igennem en opsigelsessamtale, hvor nogen forsøger at
holde på dig. Du bestiller nyt, og systemet ordner resten.</p>

<p>Alligevel udskyder rigtig mange danskere skiftet i årevis, og det er dyrt. Har du haft
samme abonnement i tre år, er sandsynligheden stor for, at du betaler mere end nye kunder
for det samme produkt. Det er ikke ond vilje fra udbyderne — det er bare sådan markedet
fungerer: konkurrencen om nye kunder er hård, og de bedste priser går til dem, der skifter.</p>

<h2>Trin for trin</h2>

<ol class="trin">
<li><strong>Find dit nuværende forbrug og din binding</strong>
Log ind hos dit nuværende selskab og notér tre ting: dit dataforbrug de seneste tre
måneder, om du har binding, og om der er restgæld på en telefon købt på afbetaling.</li>
<li><strong>Vælg det nye abonnement</strong>
Sammenlign på pris pr. GB, ikke kun på månedspris, og tjek dækningen på din adresse, hvis
du skifter til et andet netværk.</li>
<li><strong>Bestil og oplys dit nummer</strong>
Under bestillingen vælger du, at du vil beholde dit nummer, og indtaster det. Nogle
udbydere beder om dit CPR-nummer til identifikation — det er normalt.</li>
<li><strong>Vælg eSIM eller fysisk simkort</strong>
eSIM er hurtigst, hvis din telefon understøtter det. Ellers kommer et fysisk kort med
posten inden for et par hverdage.</li>
<li><strong>Afvent flytningen</strong>
Du får typisk besked om, hvornår nummeret flyttes. Hold den gamle telefon tændt indtil da.
Selve skiftet tager sjældent mere end nogle minutter.</li>
<li><strong>Tjek at alt virker</strong>
Ring et opkald, send en sms, og tjek at mobildata virker. Slå datastop til med det samme.
Har du tofaktorgodkendelse på sms til bank eller MitID, så bekræft at det stadig kommer
igennem.</li>
</ol>

<h2>De fem ting der oftest går galt</h2>

<table>
<thead><tr><th>Problem</th><th>Hvad du gør</th></tr></thead>
<tbody>
<tr><td>Restgæld på telefonen dukker op som en stor regning</td><td>Spørg om restgælden <em>før</em> du bestiller. Den følger ikke med til det nye selskab.</td></tr>
<tr><td>Du opsagde selv det gamle abonnement</td><td>Gør det ikke. Opsiger du selv, kan nummeret nå at blive lukket, før det kan flyttes.</td></tr>
<tr><td>Sms med koder fra banken kommer ikke frem</td><td>Vent til porteringen er helt gennemført, genstart telefonen, og kontakt derefter udbyderen.</td></tr>
<tr><td>eSIM aktiveres ikke</td><td>Kræver ofte wi-fi og en telefon, der ikke er simlåst. Genstart, og prøv igen.</td></tr>
<tr><td>Voicemail og indstillinger er væk</td><td>Nogle indstillinger følger ikke med. De sættes op igen i den nye udbyders app.</td></tr>
</tbody>
</table>

<h2>Hvornår bør du skifte?</h2>

<p>Min anbefaling er at kigge på abonnementet en gang om året — sæt en påmindelse samme
dag hvert år. Tjek tre ting: hvad du betaler, hvad du reelt bruger, og hvad tilsvarende
abonnementer koster i dag. I langt de fleste tilfælde kan der spares penge, enten ved at
skifte selskab eller ved at flytte ned i datamængde hos det, du allerede har.</p>

</section>
"""

GUIDE_DATA = """
<section class="sektion baand-smal artikel">

<div class="udtag">
<p><strong>Kort svar:</strong> De fleste danskere har brug for 15–30 GB om måneden. Bruger
du primært wi-fi hjemme og på arbejde, rækker 5–10 GB. Streamer du video på farten eller
bruger hotspot til laptop, skal du op i 50–100 GB. Under 5 procent har reelt brug for
fri data.</p>
</div>

<h2>Find dit faktiske forbrug på to minutter</h2>

<p>Alt andet end dit eget måledata er gætværk. Sådan finder du det:</p>

<ul>
<li><strong>iPhone:</strong> Indstillinger → Mobildata. Rul ned til statistik. Bemærk at
tallet kan dække en lang periode — nulstil det ved månedsskifte for et rent tal.</li>
<li><strong>Android:</strong> Indstillinger → Netværk og internet → Dataforbrug. Her kan du
se forbrug pr. måned og pr. app.</li>
<li><strong>Din udbyders app:</strong> Den mest præcise kilde, fordi den viser præcis det,
du faktisk faktureres for, opgjort pr. afregningsperiode.</li>
</ul>

<p>Kig på tre måneder, ikke én. Én måned med ferie eller sygdom giver et misvisende
billede. Tag det højeste af de tre og læg 20 procent til.</p>

<h2>Sådan oversætter du forbrug til abonnement</h2>

<table>
<thead><tr><th>Dit forbrug</th><th>Vælg</th><th>Hvorfor</th></tr></thead>
<tbody>
<tr><td>Under 4 GB</td><td>5–10 GB</td><td>Marginalprisen for at gå op er så lav, at bufferen er gratis tryghed</td></tr>
<tr><td>4–12 GB</td><td>15–20 GB</td><td>Plads til en travl måned uden at skulle tænke over det</td></tr>
<tr><td>12–25 GB</td><td>30–50 GB</td><td>Prisspringet er lille, og du undgår overforbrug helt</td></tr>
<tr><td>25 GB–[[FRI_BEV]] GB</td><td>100 GB eller mere med loft</td><td>Her er pris pr. GB typisk lavest i min sammenligning</td></tr>
<tr><td>Over [[FRI_BEV]] GB</td><td>Fri data</td><td>Over den grænse er fri data billigere end et abonnement med loft (beregnet på dagens priser)</td></tr>
</tbody>
</table>

<p>Mønsteret er værd at lægge mærke til: jeg anbefaler næsten altid ét trin højere end dit
målte forbrug. Det skyldes prisstrukturen på det danske marked, hvor springet mellem
kategorier ofte kun er 20–30 kr., mens datamængden fordobles eller tredobles. Den ekstra
tyver køber dig fuldstændig frihed fra at tænke over sagen — og det er sjældent en dårlig
handel.</p>

<p class="krydslink">Vil du se, hvor mange gigabyte de enkelte apps bruger i timen, har jeg
tallene for Netflix, TikTok, Spotify og resten i
<a href="/guides/hvor-meget-data/apps/">oversigten over dataforbrug pr. app</a>.</p>

<h2>Fem måder at bruge mindre data på</h2>

<ol class="trin">
<li><strong>Slå automatisk videoafspilning fra</strong>
I sociale medier afspilles video automatisk, mens du scroller. Det er den enkeltstørste
skjulte dataforbruger på de fleste telefoner.</li>
<li><strong>Hent musik og podcasts på wi-fi</strong>
Offline-download koster nul data på farten. Sæt det op til automatisk download om natten.</li>
<li><strong>Begræns streaming til standardkvalitet på mobil</strong>
Forskellen mellem HD og standard på en telefonskærm er lille. Dataforbruget er tre gange
så stort.</li>
<li><strong>Slå baggrundsopdatering fra for apps du sjældent bruger</strong>
Mange apps henter data i baggrunden hele dagen uden at give dig noget.</li>
<li><strong>Hent kort til offline brug</strong>
Kortapps kan gemme hele områder lokalt. Praktisk på rejser og gratis i data.</li>
</ol>

</section>
"""


# ============================================================================
#  OM-SIDER — E-E-A-T
# ============================================================================

OM_OS = """
<section class="sektion baand-smal artikel">

<h2>Hvem jeg er</h2>

<div class="forfatter-top">
  <img src="/assets/img/emil-rostgaard.webp" width="150" height="150" alt="Emil Rostgaard"
       class="forfatter-foto" loading="lazy">
  <div>
    <p class="led" style="margin-top:0">Jeg hedder Emil Rostgaard, og Telemobil er mit projekt.
    Der er ingen redaktion og ingen salgsafdeling bag siden. Jeg har bygget den, skrevet metoden
    og læser selv selskabernes vilkår. Når der står "jeg" på Telemobil, er det mig.</p>
  </div>
</div>

<p>Jeg har arbejdet med sammenligningssider siden 2018 og har i flere år arbejdet professionelt
med søgemaskineoptimering og affiliate-markedsføring. Jeg står bag flere danske prisportaler
inden for forbrugerøkonomi, og Telemobil er den, jeg bruger mest tid på.</p>

<p>Den baggrund er både min styrke og min interessekonflikt. Jeg ved, hvordan en
sammenligningsside tjener penge, og hvor let det er at lade provisionen bestemme, hvad der
står øverst. Derfor har jeg bygget Telemobil, så det ikke kan lade sig gøre: tabellerne
sorteres efter pris, og min provision står oplyst på
<a href="/saadan-tjener-vi-penge/">siden om forretningsmodellen</a>.</p>

<p>Interessen begyndte, da jeg som handelselev flyttede hjemmefra og selv skulle betale regningerne. Mobil og
internet var to af de faste udgifter, hvor jeg hurtigt kunne se, at der var penge at spare ved
at regne efter. Det er stadig udgangspunktet for Telemobil.</p>

<p>Selv har jeg internet fra Hiper, fordi jeg synes, det er godt internet til prisen, og
mobilabonnement hos Telmore. Begge selskaber er med i min sammenligning, og jeg kan få
provision fra dem ligesom fra de andre. De får ingen fordel af, at jeg selv er kunde.</p>

<p>Jeg følger priserne dagligt, og det er mine egne tal, du ser i tabellerne og på
<a href="/mobilpriser/">siden med nøgletal</a>. Flere aviser har brugt dem, og dem kan du se
nederst på siden.</p>

<p>Læs mere om <a href="/om/emil-rostgaard/">min baggrund</a>, eller find mig på
<a href="https://www.linkedin.com/in/emil-rostgaard-702809195/" rel="me noopener"
target="_blank">LinkedIn</a>.</p>

<h2>Hvorfor Telemobil findes</h2>

<p>Teleselskaberne sælger stort set det samme — data, tale og sms på et af tre netværk — til
priser, der ligger langt fra hinanden. Det er ikke et marked, der er svært at gennemskue,
fordi produktet er kompliceret. Det er svært at gennemskue, fordi det er indrettet sådan.</p>

<p>Telemobil er bygget for at gøre det simpelt igen. Jeg samler priserne, regner dem om til
tal, der kan sammenlignes, og skriver ærligt om, hvad forskellene reelt betyder. Jeg tror
på, at en god sammenligningsside skal kunne fortælle dig, at du ikke behøver det dyre
produkt — også når jeg tjener mere på det dyre.</p>

<p>Jeg sammenligner både mobilabonnementer og internet til hjemmet. Fiber, kabel og 5G-internet
regnes efter samme metode som mobil: tilbudspris, normalpris, oprettelse og fragt lagt sammen over
det første år. Se <a href="/bredbaand/">billigste bredbånd</a> og
<a href="/internet-priser/">hvad internet koster lige nu</a>.</p>

<h2>Sådan arbejder jeg</h2>

<ul>
<li><strong>Jeg henter priser fra kilden.</strong> Alle priser hentes automatisk fra udbydernes
egne datafeeds to gange i døgnet, og hver prisændring gemmes med dato i prisarkivet.</li>
<li><strong>Jeg sorterer efter pris — altid.</strong> Provision påvirker ikke rækkefølgen.
Ingen udbyder kan købe sig til en placering eller en anbefaling.</li>
<li><strong>Jeg skriver også ulemperne.</strong> Hver udbyderomtale indeholder en liste over,
hvad der taler imod. Findes der ingen ulemper, har jeg ikke kigget godt nok efter.</li>
<li><strong>Jeg daterer alt.</strong> Priser ændrer sig. Derfor står opdateringsdatoen
øverst på hver side, så du selv kan vurdere, hvor friske tallene er.</li>
<li><strong>Jeg retter fejl offentligt.</strong> Finder du en forkert pris eller oplysning,
retter jeg den og noterer datoen.</li>
</ul>

<h2>Det jeg ikke gør</h2>

<p>Jeg måler ikke selv dækning eller hastighed ude i landet. Netværksejerne og de uafhængige
måleinstitutter har adgang til datamængder, jeg ikke kan matche, og jeg mener, det ville være
uredeligt at foregive andet. Dækningen på din adresse kommer fra Digitaliseringsstyrelsens
Bredbåndskortlægning, og min hastighedstest måler kun din egen forbindelse.</p>

<p>Jeg sælger heller ikke dine oplysninger, og jeg kræver ikke, at du opretter en bruger for
at se priser. Der er ingen formular mellem dig og tallene.</p>

<h2>Hvem står bag Telemobil</h2>

<p>Telemobil drives af <strong>Emro Media</strong>, CVR-nummer <strong>46727533</strong>,
med adresse i Aarhus. Du kan slå selskabet op i
<a href="https://datacvr.virk.dk/enhed/virksomhed/46727533" rel="noopener nofollow"
target="_blank">Det Centrale Virksomhedsregister</a> og se stiftelsesdato,
branchekode og ansvarlig ledelse.</p>

<p>Jeg skriver det, fordi det kan efterprøves. Der findes mange
sammenligningssider, hvor det ikke fremgår, hvem der ejer dem, eller om der
overhovedet står et registreret selskab bag. Det bør du kunne kontrollere, før
du bruger tal fra et site til at træffe en beslutning om din egen økonomi.</p>

<p>Emro Media er mit eget firma, og det redaktionelle ansvar er mit. Jeg gennemgår
selskabernes vilkår og har fastlagt metoden bag sammenligningerne. Se
<a href="/metode/">hvordan jeg regner</a>.</p>

<h2>Kontakt og rettelser</h2>

<p>Har du fundet en fejl, mangler du en udbyder i sammenligningen, eller vil du bare stille
et spørgsmål, kan du skrive til mig via <a href="/kontakt/">kontaktsiden</a>. Jeg svarer på
alle henvendelser om faktuelle fejl.</p>

</section>
"""

TJENER_PENGE = """
<section class="sektion baand-smal artikel">

<div class="udtag">
<p><strong>Kort svar:</strong> Telemobil er gratis for dig at bruge. Jeg tjener penge på
provision, når du bestiller et abonnement via et af mine links. Det koster dig ikke mere.
Provisionen afgør, hvilke selskaber der har priser i tabellerne, men ikke rækkefølgen eller
hvad jeg skriver om dem.</p>
</div>

<h2>Hvordan provisionen fungerer</h2>

<p>Når du klikker på et link til en udbyder på Telemobil, registreres det, at du kom fra
os. Bestiller du derefter et abonnement, modtager jeg et beløb fra udbyderen. Klik alene
udløser ingen provision. Beløbet betales af
udbyderen som en del af deres markedsføringsbudget — det lægges ikke oven i din pris, og
du betaler nøjagtig det samme, som hvis du var gået direkte til deres hjemmeside.</p>

<h2>Hvad provisionen påvirker</h2>

<p><strong>Hvem der er med.</strong> Priserne kommer automatisk fra selskaber, jeg har en
aftale med gennem affiliatenetværket Adtraction. Derfor er ikke alle danske selskaber med,
og sammenligningen dækker ikke hele markedet.</p>
<p>Lige nu har jeg en provisionsaftale med disse selskaber: [[PROVISION_SELSKABER]].</p>

<h2>Hvad provisionen ikke påvirker</h2>

<ul>
<li><strong>Rækkefølgen i tabellerne.</strong> Tabellerne sorteres efter den metode, der
står over hver tabel — som regel snitprisen det første år. Provision indgår aldrig. Se
<a href="/metode/#rangering">sådan rangerer jeg</a>.</li>
<li><strong>Hvad jeg skriver.</strong> Ulemper står i mine omtaler, uanset om jeg tjener på
udbyderen. En udbyder kan ikke få en kritisk formulering fjernet.</li>
</ul>

<h2>Hvorfor jeg fortæller det så tydeligt</h2>

<p>Efter markedsføringsloven skal kommerciel påvirkning fremgå klart. Jeg mener desuden, at
det er en forudsætning for, at du kan bruge siden fornuftigt: du skal vide, hvad min
interesse er, så du selv kan vurdere mine anbefalinger. Derfor står afsløringen ved hver
prisliste, før du ser priserne, og i bunden af alle sider — ikke gemt på en underside,
ingen finder.</p>

<h2>Min interessekonflikt, sagt ligeud</h2>

<p>Der findes én reel interessekonflikt, og jeg vil hellere skrive den frem end lade som om,
den ikke findes: jeg tjener typisk mere på dyre abonnementer end på billige. Mit svar på
det er metoden — sortering efter snitpris, faste kriterier og en redaktionel linje, hvor jeg
konsekvent skriver, at de fleste danskere ikke har brug for fri data. Du er velkommen til
at holde mig op på det.</p>

</section>
"""

METODE = """
<section class="sektion baand-smal artikel">

<h2>Datagrundlag</h2>

<p>Mine priser hentes automatisk fra udbydernes egne datafeeds to gange i døgnet, og
opdateringsdatoen fremgår øverst på hver side. Vilkår, der ikke står i feedet — fx fair use
og kundeservice — kontrollerer jeg selv på selskabernes sider og skriver datoen ved.</p>

<p>Halter et selskabs datafeed efter selskabets egen hjemmeside, for eksempel under en kort
kampagne, lægger jeg den aktuelle pris ind i hånden. Abonnementet er så mærket med «Pris aflæst
på» efterfulgt af kilde og dato. Rettelsen falder væk af sig selv, når feedet er opdateret,
eller kampagnen slutter.</p>

<p>Hvor en udbyder markedsfører en tidsbegrænset kampagnepris, viser jeg både kampagneprisen
og normalprisen, når begge er oplyst. Er kampagneperioden kortere end tolv måneder,
regner jeg med normalprisen i mine sammenligninger, fordi det er den pris, du kommer til at
betale i det meste af året.</p>

<h2 id="internet">Sådan regner jeg på internet</h2>

<p>Internet til hjemmet regnes efter samme princip som mobil: tilbudspris, normalpris og
oprettelse lagt sammen over det første år. Fragt af router tæller med, når selskabet oplyser
den. Hastigheden er den, selskabet oplyser, ikke en, jeg har målt. Hvad der kan leveres på en
adresse, kommer fra Digitaliseringsstyrelsens Bredbåndskortlægning. Se
<a href="/bredbaand/">alle bredbåndstilbud</a>, eller
<a href="/bredbaand/adressetjek/">tjek din egen adresse</a>.</p>

<h2>Beregninger</h2>

<ul>
<li><strong>Pris pr. GB</strong> = månedspris divideret med inkluderet datamængde.
Abonnementer med fri data indgår ikke, da tallet ikke er meningsfuldt.</li>
<li><strong>Årsomkostning</strong> = tolv måneders pris plus eventuelt oprettelsesgebyr,
inklusive prisstigning efter kampagneperiode.</li>
<li><strong>Datamængde</strong> opgøres som den mængde, der kan bruges i Danmark. EU-loft
angives særskilt, hvor det afviger.</li>
</ul>

<h2>Vurderingskriterier</h2>

<table>
<thead><tr><th>Kriterium</th><th>Vægt</th><th>Hvordan jeg vurderer</th></tr></thead>
<tbody>
<tr><td>Pris</td><td>Høj</td><td>Månedspris og pris pr. GB sammenlignet med markedet</td></tr>
<tr><td>Vilkår</td><td>Høj</td><td>Binding, oprettelse, opsigelsesvarsel, prisgaranti</td></tr>
<tr><td>Netværk</td><td>Middel</td><td>Hvilket net udbyderen kører på og eventuelle begrænsninger</td></tr>
<tr><td>Gennemsigtighed</td><td>Middel</td><td>Hvor let det er at finde de faktiske vilkår</td></tr>
<tr><td>Kundeservice</td><td>Lav</td><td>Kanaler og tilgængelighed, ikke egne målinger</td></tr>
</tbody>
</table>

<h2>Provision og redaktionelle principper</h2>

<p>Udbydere har ingen indflydelse på mit indhold og ser det ikke før udgivelse.
Provisionsaftaler påvirker hverken sortering, vurdering eller ordvalg. Læs mere om
<a href="/saadan-tjener-vi-penge/">min forretningsmodel</a>.</p>

<h2>Rettelser</h2>

<p>Jeg retter faktuelle fejl hurtigst muligt og noterer datoen for rettelsen. Har du fundet
en fejl, så <a href="/kontakt/">skriv til mig</a>.</p>

</section>
"""
