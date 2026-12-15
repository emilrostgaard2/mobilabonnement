# -*- coding: utf-8 -*-
"""Langt indhold til de seks kategorisider (del 1)."""

from skabelon import kr


def fri_tale(D, t):
    return f"""
<section class="sektion baand-smal artikel">
{t['gennemgang']}

<div class="udtag">
<p><strong>Kort svar:</strong> Billigste mobilabonnement med fri tale koster
{kr(D['pris_fritale'])} kr. om måneden i normalpris. {D['ft_med']} af {D['ft_alle']} abonnementer i min
sammenligning har fri tale, så valget handler mest om, hvor meget data du skal have ved siden af.
Fri tale dækker opkald til danske mobil- og fastnetnumre, men <em>ikke</em> særnumre og opkald til
udlandet.</p>
</div>

[[fritale_trin]]

[[fritale_net]]

<h2>Fri tale mod timepakker — hvornår kan det betale sig?</h2>

<p>De allerbilligste abonnementer har ikke fri tale, men en timepakke med et fast antal
timers taletid om måneden. De er billigere, og taler du kun lidt, er de et bedre køb.
Spørgsmålet er, hvor meget du faktisk taler.</p>

<p>Fem timers taletid om måneden svarer til cirka ti minutter om dagen. Skriver du mest
beskeder og ringer kun, når det er nødvendigt, er det rigeligt. Taler du dagligt med familie
eller i arbejdstiden, er det ikke.</p>

<table>
<thead><tr><th>Du taler ca.</th><th>Vælg</th><th>Fordi</th></tr></thead>
<tbody>
<tr><td>Under 10 min./dag</td><td>Timepakke</td><td>Du holder dig under fem timer om måneden</td></tr>
<tr><td>Over 10 min./dag</td><td>Fri tale</td><td>Du bruger mere end fem timer om måneden</td></tr>
<tr><td>Svinger meget</td><td>Fri tale</td><td>En enkelt måned med lange samtaler kan sprænge en timepakke</td></tr>
</tbody>
</table>

[[fritale_timepakker]]

<p>Taler du mere, end pakken rækker til, betaler du for de ekstra minutter efter selskabets
prisliste. Er du i tvivl om dit forbrug, så find tallet først. Det tager to minutter.</p>

<h2>Sådan finder du ud af, hvor meget du taler</h2>

<p>Du behøver ikke gætte. Tallet findes allerede på din telefon.</p>

<ol class="trin">
<li><strong>På iPhone</strong>
Åbn Telefon-appen og gå til Seneste. Under Indstillinger → Telefon findes desuden
opkaldsstatistik hos nogle operatører. Den mest præcise kilde er dog din udbyders app.</li>
<li><strong>På Android</strong>
Åbn Telefon-appen, gå til opkaldshistorik og se opkaldsvarigheder. Nogle producenter
viser en samlet månedsstatistik direkte.</li>
<li><strong>I din udbyders app</strong>
Her står det faktiske forbrug pr. afregningsperiode. Det er det tal, du skal bruge, fordi
det matcher, hvordan du faktisk faktureres.</li>
</ol>

<p>Kig på tre måneder og tag den højeste. Ligger du klart under timepakkens loft i alle tre,
kan du vælge timepakken og spare pengene.</p>

<h2>Fri tale i EU — hvad gælder der?</h2>

<p>Inden for EU gælder roamingreglerne, der som udgangspunkt betyder, at du kan bruge dit
danske abonnement på samme vilkår, som hvis du var hjemme. Det gælder også fri tale: du
kan ringe til danske numre fra Spanien uden ekstra betaling.</p>

<p>Der er to forbehold. For det første har de fleste abonnementer et loft på, hvor meget
<em>data</em> du kan bruge i EU, selvom tale er fri. For det andet gælder reglerne kun
midlertidigt ophold — bor du permanent i et andet EU-land og bruger et dansk abonnement
hele året, kan udbyderen efter en periode opkræve tillæg. Det rammer stort set kun
udlandsdanskere, men det er værd at vide.</p>

<div class="advarsel">
<p><strong>Uden for EU er der ingen beskyttelse.</strong> Storbritannien, Schweiz, Tyrkiet,
USA og resten af verden falder uden for roamingreglerne. Her gælder udbyderens egne
takster, og de kan være meget høje. Slå dataroaming fra, tjek minuttaksten for landet, og
overvej et lokalt eSIM til data, mens du beholder dit danske nummer til opkald.</p>
</div>

<h2>Hvad fri tale ikke dækker</h2>
<p>Fri tale betyder fri tale til danske numre. Det er den korte version, og det
er også dér, misforståelserne opstår. Her er hele billedet.</p>

[[tabel_fritale_undtagelser]]

<h3>Servicenumre er den dyreste fælde</h3>
<p>Numre der begynder med 90, og tilsvarende betalingsnumre i udlandet, er
aldrig med i fri tale. De kan koste flere kroner i minuttet eller et fast beløb
pr. opkald, og det gælder uanset hvilket abonnement du har.</p>
<p>Får du et ubesvaret opkald fra et ukendt udenlandsk nummer, så ring ikke
tilbage uden at tjekke nummeret først. Det er et kendt svindelmønster, hvor
opkaldet går til et dyrt betalingsnummer. Slå det op i
<a href="/hvem-ringer-til-mig/">hvem ringer til mig</a>.</p>

<h3>Ringer du fast til udlandet?</h3>
<p>Så er fri tale ikke løsningen — det er en udlandspakke eller et opkald over
internettet. Jeg har samlet takster pr. område i guiden til
<a href="/guides/mobilabonnement-i-udlandet/ringe-til-udlandet/">hvad det koster
at ringe til udlandet</a>.</p>

[[fritale_sms]]

</section>
"""


def bedste(D, t):
    return f"""
<section class="sektion baand-smal artikel">
{t['gennemgang']}

<div class="udtag">
<p><strong>Kort svar:</strong> Der findes ikke ét bedste mobilabonnement — der findes et
bedste abonnement til din situation. Bor du i en by og bruger under 30 GB, er det
billigste abonnement, der dækker dit forbrug, også det bedste. Bor du på landet eller
pendler langt, er netværket vigtigere end prisen, og så er et abonnement på TDC NET
oftest det bedste valg, selvom det koster mere.</p>
</div>

<h2>Hvorfor "bedste" er et sværere spørgsmål end "billigste"</h2>

<p>Billigst kan afgøres med en sortering. Bedst kan ikke, fordi det afhænger af, hvad du
vægter. En pendler i Vestjylland og en studerende på Nørrebro kan begge have ret i, at de
har markedets bedste abonnement — og det er to helt forskellige produkter.</p>

<p>Det, jeg kan gøre, er at gøre kriterierne eksplicitte, så du selv kan se, hvor du lander.
Telemobil-scoren går fra 0 til 100 og er bygget af de parametre, der står i tabellen, med den vægt,
der står ud for hver.</p>

[[bedste_vaegte]]

<p>Bemærk hvad der <em>ikke</em> er på listen. Mobilnettet indgår ikke i scoren, fordi det
bedste net afhænger af din adresse. Derfor har landet og pendling deres egen række i tabellen
nedenfor. Jeg laver heller ikke egne hastighedsmålinger. Til det henviser jeg til Teknologisk
Instituts måling længere nede.</p>

<h2>Bedste abonnement efter hvem du er</h2>

<p>Den mest brugbare måde at svare på spørgsmålet er at dele brugerne op. Find det behov, der
ligner dit mest. Hvert valg er fundet med en fast regel, som står under behovet.</p>

[[bedste_efter_behov]]

<p>Bor du på landet eller ved kysten, så brug rækken med TDC NET som udgangspunkt, og tjek
dækningen på din adresse på <a href="/daekningskort/">dækningskortet</a>, før du bestiller. Er
mobilen hjemmets internet, så se først, om
<a href="/guides/mobilabonnement-eller-bredbaand/">mobilabonnement eller bredbånd</a> er billigst
for jer. Skal flere i husstanden have abonnement, står regnestykket på siden om
<a href="/mobilabonnement-til-familie/">mobilabonnement til familien</a>.</p>

<h2>Er dyrere abonnementer bedre?</h2>

<p>Ikke på selve mobilforbindelsen. Det er det vigtigste at forstå om mobilmarkedet:
der findes kun tre mobilnetværk i Danmark, og alle selskaber lejer sig ind på et af dem.
Et abonnement til 49 kr. og et til 299 kr. kan køre på præcis de samme master med præcis
den samme hastighed.</p>

<p>Det, du betaler ekstra for i den dyre ende, er fire ting: adgang til TDC NET, som har klaret
sig bedst i målingerne, bemandet kundeservice og fysiske butikker, tillægsydelser som streaming eller
forsikring, og i nogle tilfælde en prioritering af din trafik, når nettet er belastet.</p>

<p>Om det er pengene værd afhænger fuldstændig af, om du bruger det. Bor du et sted, hvor
alle tre net leverer fuld dækning, og har du aldrig ringet til kundeservice, betaler du et
tillæg for noget, du ikke får glæde af. Bor du derimod et sted med svingende dækning,
eller er du utryg ved selv at sætte et eSIM op, kan de ekstra 100 kr. om måneden være
blandt de bedst brugte penge i dit budget.</p>

<div class="tip">
<h3>Test det, mens du kan fortryde</h3>
<p>Køber du abonnementet online, har du som udgangspunkt fortrydelsesret efter
forbrugeraftaleloven. Brug den aktivt: test dækningen hjemme, på arbejdet, i kælderen og
på din pendlerrute i de første dage. Det er den eneste rigtige måde at finde ud af, om et
billigere net kan bruges der, hvor du faktisk er.</p>
</div>

<h2>Hvad med tests og anmeldelser?</h2>

<p>Der findes målinger af de danske mobilnet, og de er værd at kende. Teknologisk
Institut har gennem en årrække målt netkvalitet, og TDC NET har konsekvent klaret sig
bedst i den type måling. Forbrugerrådet Tænk har lavet omfattende sammenligninger af
abonnementer, om end de ikke opdateres løbende.</p>

<p>Brugeranmeldelser på for eksempel Trustpilot kan sige noget om kundeservice, men skal
læses med forbehold. Folk skriver anmeldelser, når noget går galt eller går overraskende
godt, og sjældent når alt bare virker. En udbyder med få anmeldelser og høj score er ikke
nødvendigvis bedre end en med mange anmeldelser og lidt lavere score.</p>

<p>Derfor vejer anmeldelser kun 10 % i <a href="/telemobil-score/">Telemobil-scoren</a>,
og scoren vægtes efter, hvor mange anmeldelser selskabet har. Pris, data og vilkår afgør
resten.</p>

<h2>Sådan finder du dit bedste abonnement på ti minutter</h2>

<ol class="trin">
<li><strong>Find dit dataforbrug</strong>
Telefonens indstillinger, seneste tre måneder, tag det højeste og læg 20 procent til.</li>
<li><strong>Afgør om netværket betyder noget for dig</strong>
Tjek dækningskortet på din bopæl, arbejdsplads og pendlerrute. Er alle tre net grønne,
kan du vælge frit efter pris.</li>
<li><strong>Sortér efter prisen over 12 måneder inden for din datakategori</strong>
Ikke efter den viste pris. Et introtilbud på to måneder siger ikke, hvad året koster.</li>
<li><strong>Tjek vilkårene på de to-tre bedste</strong>
Er prisen en kampagnepris? Er der binding? Hvor meget EU-data følger med?</li>
<li><strong>Bestil, og test i fortrydelsesperioden</strong>
Slå datastop til med det samme, og test dækningen de steder, du faktisk er.</li>
</ol>

</section>
"""


def uden_data(D, t):
    return f"""
<section class="sektion baand-smal artikel">
{t['gennemgang']}

<div class="udtag">
<p><strong>Kort svar:</strong> {(f"Mobilabonnement uden data findes stadig, men udvalget er lille. "
f"Priserne starter omkring {kr(D['pris_udendata'])} kr. om måneden for et abonnement med taletid og sms.")
if D.get('pris_udendata') else
"Der er ingen abonnementer helt uden data i min sammenligning lige nu. Et lille dataabonnement "
"koster ofte det samme, og du kan slå mobildata fra i telefonen."} Alternativt findes forbrugsafregnede abonnementer, hvor du
betaler 0 kr. i fast pris og kun for de minutter og sms'er, du faktisk bruger. For mange
er et lille dataabonnement dog reelt billigere end et rent taleabonnement.</p>
</div>

<h2>Hvad er et mobilabonnement uden data?</h2>

<p>Det er et abonnement, hvor du kan ringe og sende sms, men hvor der ikke er inkluderet
mobildata. Telefonen kan stadig gå på internettet — men kun via wi-fi. Alt andet fungerer
som normalt: du kan ringe, blive ringet op, sende og modtage beskeder.</p>

<p>Kategorien er blevet mindre gennem årene, fordi data er blevet så billigt, at de fleste
udbydere har droppet de rene taleprodukter. Det efterlader tre reelle muligheder på det
danske marked i dag:</p>

<table>
<thead><tr><th>Type</th><th>Sådan virker det</th><th>Bedst til</th></tr></thead>
<tbody>
<tr><td><strong>Fast abonnement uden data</strong></td><td>Fast månedspris for taletid og sms, 0 GB data</td><td>Dig der vil have en forudsigelig regning</td></tr>
<tr><td><strong>Forbrugsafregnet</strong></td><td>0 kr. i fast pris, du betaler pr. minut og pr. sms</td><td>Meget lavt og uregelmæssigt forbrug</td></tr>
<tr><td><strong>Taletidskort</strong></td><td>Du fylder penge på forud og kan ikke overskride</td><td>Børn, ekstra telefon, fuld udgiftskontrol</td></tr>
</tbody>
</table>

<h2>Den ubehagelige sandhed: det er sjældent billigst</h2>

<p>Her adskiller jeg mig fra en del andre sider, og jeg mener, det er vigtigt at sige rent
ud. Et abonnement uden data er ofte <em>ikke</em> den billigste løsning, selvom det
intuitivt burde være det.</p>

<p>Årsagen er, at konkurrencen i Danmark foregår på dataabonnementer. Der er dusinvis af
selskaber, der slås om kunder med 5–20 GB, og priserne er presset helt i bund. De rene
taleprodukter er derimod en lille niche uden reel priskrig, og derfor følger prisen ikke
med ned.</p>

<p>I praksis betyder det, at du ofte kan få et abonnement med fri tale <em>og</em> 5 GB
data til nogenlunde samme pris som et rent taleabonnement — og nogle gange billigere. Og
har du først dataen, kan du bare lade være med at bruge den, eller slå mobildata fra i
telefonens indstillinger.</p>

<div class="tip">
<h3>Det praktiske råd</h3>
<p>Vil du undgå mobildata helt, er den enkleste løsning at købe et billigt abonnement med
en lille datapakke og slå mobildata fra på telefonen. På iPhone: Indstillinger →
Mobildata → slå fra. På Android: Indstillinger → Netværk og internet → Mobilnetværk →
slå mobildata fra. Så har du et abonnement uden data i praksis, til en pris der er sat af
et marked med rigtig konkurrence.</p>
</div>

<h2>Hvornår giver det alligevel mening?</h2>

<p>Der er fire situationer, hvor et rent taleabonnement eller et forbrugsafregnet
abonnement er det rigtige valg, og hvor jeg anbefaler det uden forbehold.</p>

<ul>
<li><strong>Telefon nummer to.</strong> En arbejdstelefon, en sommerhustelefon eller en
telefon i bilen, der kun skal kunne ringe. Her er et forbrugsafregnet abonnement til 0 kr.
i fast pris ofte den billigste løsning overhovedet, fordi du kun betaler i de måneder,
telefonen faktisk bruges.</li>
<li><strong>Barnets første telefon.</strong> Ingen data betyder ingen sociale medier og
ingen YouTube uden for hjemmets wi-fi. For mange forældre er det ikke en begrænsning — det
er hele pointen. Se min side om
<a href="/mobilabonnement-til-boern/">mobilabonnement til børn</a>.</li>
<li><strong>Bevidst mindre skærmtid.</strong> Nogle vælger det aktivt for at bryde vanen
med at tjekke telefonen konstant. Uden mobildata bliver telefonen igen et
kommunikationsværktøj frem for en underholdningsmaskine.</li>
<li><strong>Ældre pårørende der kun ringer.</strong> Hvis telefonen udelukkende bruges til
opkald, er der ingen grund til at betale for data. Her vejer enkel og bemandet
kundeservice dog tungere end de sidste tyve kroner.</li>
</ul>

<h2>Forbrugsafregnet: sådan regner du på det</h2>

<p>Forbrugsafregnede abonnementer har typisk 0 kr. i fast månedspris og en takst pr.
minut og pr. sms. Det lyder ubetinget godt, men det kan blive dyrt, hvis forbruget
alligevel er der.</p>

<p>Regnestykket er enkelt. Med en takst omkring en halv krone pr. minut koster hundrede
minutters tale cirka 50 kr. Det er stadig billigt. Men bruger du 300 minutter, altså ti
minutter om dagen, lander du omkring 150 kr. — og der er du langt over, hvad et almindeligt
abonnement med fri tale og data ville have kostet.</p>

<table>
<thead><tr><th>Dit taleforbrug</th><th>Forbrugsafregnet koster ca.</th><th>Bedre valg?</th></tr></thead>
<tbody>
<tr><td>Under 30 min./md.</td><td>Under 20 kr.</td><td>Nej, forbrugsafregnet er klart billigst</td></tr>
<tr><td>30–100 min./md.</td><td>20–50 kr.</td><td>Tæt løb — begge dele fungerer</td></tr>
<tr><td>100–200 min./md.</td><td>50–100 kr.</td><td>Ja, vælg fast abonnement med fri tale</td></tr>
<tr><td>Over 200 min./md.</td><td>Over 100 kr.</td><td>Ja, klart. Fri tale er billigere</td></tr>
</tbody>
</table>

<p>Bemærk at taksterne varierer mellem udbydere, og at nogle har opkaldsafgift oveni
minutprisen. Tjek altid de aktuelle takster hos udbyderen, før du vælger.</p>

<h2>Sådan sikrer du, at der ikke bliver brugt data</h2>

<p>Har du et abonnement uden data, kan telefonen stadig forsøge at bruge mobildata, og hos
nogle udbydere udløser det en takst pr. megabyte. Det er den klassiske fælde. Sådan lukker
du den:</p>

<ol class="trin">
<li><strong>Slå mobildata fra i telefonen</strong>
Det er første og vigtigste skridt. Wi-fi virker stadig.</li>
<li><strong>Slå dataroaming fra</strong>
Særligt vigtigt hvis du rejser. Ligger under mobilindstillinger.</li>
<li><strong>Bed udbyderen om datastop eller dataspærring</strong>
De fleste kan spærre helt for data på abonnementet. Det er det sikreste, fordi det
virker uanset hvad der sker i telefonens indstillinger.</li>
<li><strong>Tjek første regning</strong>
Kig efter poster med data eller mb. Er der noget, så ring med det samme — det er nemmere
at få rettet den første måned.</li>
</ol>

<h2>Uden data mod taletidskort</h2>

<p>De to ting minder om hinanden, men fungerer forskelligt. Et abonnement har en fast
månedspris og faktureres bagud. Et taletidskort er forudbetalt: du fylder penge på, og når
de er brugt, stopper det.</p>

<p>Taletidskortets store fordel er, at det er umuligt at få en overraskelsesregning. Det
gør det til et stærkt valg til børn og til alle, der vil have absolut udgiftskontrol.
Ulempen er, at du selv skal huske at fylde op, og at prisen pr. minut typisk er højere end
på et abonnement.</p>

<p>Et abonnement uden data er omvendt nemmere i hverdagen — der er ingenting, du skal
huske — men du kan i princippet bruge mere, end du havde tænkt dig, hvis der ikke er
spærret for data.</p>

</section>
"""
