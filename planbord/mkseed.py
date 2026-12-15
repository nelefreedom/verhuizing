import json,os,re
T=[]
def add(b,l,t,d="",s="todo"):
    T.append(dict(t=t,b=b,l=l,d=d,s=s))
V,F,A,R="vast","fysiek","admin","verbouwing"
# vaste data
for d,t in [("2026-12-18","Plan aannemer: afspreken wat op 18-02 minimaal bewoonbaar is"),
 ("2027-01-20","Einde financieringsvoorbehoud"),("2027-01-25","Waarborg/bankgarantie € 41.000 bij notaris"),
 ("2027-02-04","Hypotheekstukken bij notaris"),("2027-02-18","Levering Spakenburgstraat 43 (09:45 inspectie, 10:45 notaris)"),
 ("2027-02-22","Levering Glitterstraat 5 (09:00 inspectie, 10:00 notaris)")]:
    add("dec" if d<"2027-01-01" else ("jan" if d<"2027-02-01" else ("feb" if d<"2027-02-18" else "dagen")),V,t,d)
dec=[(F,"Geen externe opslag: met aannemer stofvrije ruimte voor spullen afspreken","2026-12-18","done"),
(F,"Besluit: busje + helpers of verhuisbedrijf","2026-12-16"),(F,"Verhuisdagen kiezen (18–21-02) en in agenda","2026-12-16"),
(F,"Rondgang per kamer: mee / verkopen / weggeven / weg","2026-12-19"),(F,"Verkopen via Marktplaats","2026-12-20"),
(F,"Kringloop: ophaalafspraak","2026-12-20"),(F,"Grofvuil: afspraak maken","2026-12-20"),
(F,"Luke ruimt zijn kamer op","2026-12-23"),(F,"Schuur en vliering leeg","2026-12-27"),
(F,"Verhuisdozen, tape, stift, noppenfolie verzamelen","2026-12-27"),(F,"Spullen die niet in de weg staan alvast naar Spakenburgstraat",""),
(F,"Inpakken wat niet nodig is tot maart","2026-12-24"),
(A,"Lijst organisaties met je adres (bank, mail, huishoudboekje)","2026-12-28"),
(A,"Per organisatie: online? per welke datum?","2026-12-28"),
(A,"Energie, water, internet aanmelden per 18-02","2026-12-29"),(A,"Opstalverzekering Spakenburgstraat per 18-02","2026-12-29"),
(A,"Huisarts, tandarts, apotheek: werkgebied 1107 WN?","2026-12-30")]
for x in dec: add("dec",x[0],x[1],x[2],x[3] if len(x)>3 else "todo")
for t in ["Dozen labelen per kamer + 'open eerst'","Busje of verhuisbedrijf definitief boeken","Helpers vragen",
 "Luke's tijdelijke slaapplek afspreken","Plan voor katten en Timmy op verhuisdag"]: add("jan",F,t,"2027-01-31")
add("jan",A,"Verhuizing gemeente doorgeven (mijn.amsterdam.nl), jij en Luke","2027-01-21")
add("jan",A,"PostNL: post doorsturen vanaf 18-02","2027-01-21")
for t in ["Rest inpakken","Meubels demonteren","Koelkast en vriezer leegeten","'Open eerst'-doos maken"]: add("feb",F,t,"2027-02-17")
for t in ["Banken: Rabobank, Triodos, N26, Wise","Fondsenplatform","Pensioenfondsen","KvK Into Outcome: vestigingsadres",
"Opdrachtgevers en coöperatie: factuuradres","Facturen, briefpapier, website, e-mailhandtekening","Boekhouding (SnelStart) en accountant",
"Inboedelverzekering: adres + verbouwing","Aansprakelijkheidsverzekering: adres","Zorgverzekeraar controleren","Huisarts, tandarts, apotheek: adres",
"Luke: opleiding, therapeut, abonnementen","Chipregistratie Timmy en katten","Dierenarts","Hondenbelasting controleren",
"Auto: adres + parkeervergunning","OV-chipkaart, ANWB, deelauto","Abonnementen: krant, streaming, sport, goede doelen, webshops",
"Naambordje brievenbus en deurbel"]: add("feb",A,t,"2027-02-18")
for t,d in [("Inspectie Spakenburgstraat: foto's en meterstanden","2027-02-18"),("Katten eerst in afgesloten kamer","2027-02-18"),
("Transport","2027-02-19"),("Spullen bij Marc meenemen (ladekastje, Luke's kleed, dozen)","2027-02-19"),("Bedden als eerste in elkaar","2027-02-18"),
("Glitterstraat helemaal leeg, ook schuur en vliering","2027-02-21"),("Bezemschoon","2027-02-21"),("Alle sleutels verzamelen","2027-02-21")]: add("dagen",F,t,d)
for t,d in [("Meterstanden energie en water doorgeven (18-02 nieuw, 22-02 oud)","2027-02-22"),("Internet en tv: installatie","2027-02-18"),
("Opstal Glitterstraat opzeggen per 22-02 (na levering)","2027-02-22")]: add("dagen",A,t,d)
for t,d in [("Controle: nog post op oud adres?","2027-03-22"),("Laatste energierekening Glitterstraat nakijken","2027-03-31"),
("WOZ en gemeentebelastingen Glitterstraat stoppen","2027-03-31")]: add("na",A,t,d)
for t in ["Verwarming","Water, toilet, douche","Noodkeuken (kraan, kookplaat, koelkast)","Stroom en internet",
"Eén stofvrije, afsluitbare slaapkamer","Afsluitbare ruimte voor de katten","Plek voor álle dozen en meubels, uit het stof",
"Luke's kamer: ja/nee per 18-02"]: add("verb",R,t,"2027-02-18")
for i,x in enumerate(T):
    x["o"]=i*10
    json.dump(x,open(f"seed/t{i:03d}.json","w"),ensure_ascii=False)
print(len(T))
