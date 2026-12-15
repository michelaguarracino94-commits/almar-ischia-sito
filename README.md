# Almar Ischia — sito

Il sito di Almar Ischia: charter, tour e transfer in barca da Marina di Forio, stagione 2027.
In inglese (principale) e italiano. Le prenotazioni passano da Wix Bookings.

- Sito online (indirizzo provvisorio): https://headless-iuwjxejuwon-michelaguarracino9-1412.wix-site-host.com
- Pannello Wix: https://manage.wix.com/dashboard/3e8729b0-09b4-42e0-8d78-1d45df25eecc
- Brief: [docs/brief.md](docs/brief.md)

## Com'è fatto

Pagine HTML statiche, un foglio di stile e qualche script, senza framework né build.
Wix ospita i file e fa da backend: i servizi prenotabili, le prenotazioni e le foto delle esperienze stanno in Wix Bookings.

```
site/                  tutto quello che va online, così com'è
  *.html               pagine inglesi (index, experiences, experience, fleet, about, journal,
                       amalfi-coast, ischia, americas-cup, faq, partners)
                       e gemelle italiane (it, esperienze, esperienza, flotta, chi-siamo, diario,
                       costiera-amalfitana, isola-d-ischia, coppa-america, domande, partner)
  css/almar.css        colori, caratteri e impaginazione (direzione B, «Editoriale elegante»)
  js/layout.js         testata e piè di pagina di tutte le pagine, numero WhatsApp
  js/menu.js           la «carta» delle esperienze (home ed elenco)
  js/experience.js     la scheda di una singola esperienza con il calendario
  js/it.js             i testi italiani delle esperienze e l'ordine della carta
  js/lunch.js          la scelta pranzo a bordo / al ristorante nelle giornate intere
  js/own.js            le idee per «la tua giornata»
  js/map.js            disegna le mappe dei percorsi
  js/maps-data.js      coste e percorsi (generato da tools/build_maps.py)
  js/wix/              moduli Wix Bookings (non modificare a mano)
docs/brief.md          il brief del progetto
social/                i materiali Instagram: instagram-lancio/ (immagini pronte e piano.md con le didascalie)
                       e sorgente/ (testi, stile, disegni e foto da cui si rifanno le immagini)
brand/                 prove di brand (indice in brand/README.md)
brand/cartoline/       cartoline per gli ospiti: sei fronti e il retro (PDF e immagini)
brand/ceramica/        prova ceramica: biglietti, sottobicchieri, conferma, carta del mare (PDF e immagini)
brand/cancelleria/     prova cancelleria: biglietto, conferma di prenotazione, carta del mare (PDF e immagini)
brand/biglietti/       biglietto da visita: PDF per la tipografia, fronte e retro, anteprima (si rifà con genera.py e render.js)
tools/build_maps.py    rigenera le mappe
```

## Dove si cambiano i testi

| Cosa | Dove |
|---|---|
| Nome, descrizione inglese, prezzo «From …», durata, foto di un'esperienza | Pannello Wix → Prenotazioni → Servizi |
| Testo italiano di un'esperienza (titolo, descrizione, tabella prezzi) | `site/js/it.js`, cercando lo slug dell'esperienza |
| Ordine e numeri romani della carta | `ORDER` in `site/js/it.js` |
| Testi delle pagine (chi siamo, flotta, FAQ, diario…) | il file `.html` della pagina, in entrambe le lingue |
| Voci di menu e piè di pagina | `site/js/layout.js` |
| Pranzo a bordo / al ristorante | `site/js/lunch.js` |
| Acconto, saldo e meteo | `site/js/experience.js` |

Ogni testo va cambiato in tutte e due le lingue. In italiano si scrive sempre «alla boa», mai «alla fonda».

Il prezzo per stagione sta nella descrizione del servizio (Wix non permette un prezzo diverso per mese); nel campo prezzo resta il «From …» della bassa stagione.

## Il numero WhatsApp

In cima a `site/js/layout.js`:

```js
var WA = "";
```

Va scritto con il prefisso e senza spazi né «+», per esempio `"39333…"`. Tutti i pulsanti WhatsApp del sito (compresi quelli dei transfer) lo prendono da lì. Finché è vuoto, i pulsanti non portano da nessuna parte.

## Come si pubblica

I file in `site/` vanno caricati così come sono sul sito Wix headless (siteId `3e8729b0-09b4-42e0-8d78-1d45df25eecc`).
Il modo più semplice: aprire questo repository in Claude Code con il connettore Wix collegato e chiedere di pubblicare `site/`. Claude carica i file modificati sul sito.

I file `js/wix/` arrivano dai moduli Wix Bookings e non vanno toccati.

## Le mappe

Le mappe delle esperienze sono disegnate dal browser a partire da `site/js/maps-data.js`, che contiene le coste del Golfo e il percorso di ogni uscita.
Per cambiare un percorso o aggiungere una tappa:

1. in `tools/build_maps.py` modificare `ROUTES` (le tappe di ogni esperienza), `C` (le coordinate dei luoghi) e `NAME` (i nomi in inglese e italiano);
2. dalla cartella del repository: `pip install shapely numpy` e poi `python3 tools/build_maps.py` (circa un minuto e mezzo; la prima volta scarica i dati delle coste);
3. pubblicare `site/`.

Lo script dice se qualche percorso tocca terra. I percorsi passano in mare, a circa 300 metri dalla costa.

## Ancora da confermare

Nel sito queste informazioni compaiono tra parentesi quadre, finché non arrivano:

- prezzi di Sorrento, mezza giornata e Sant'Angelo e Ischia Ponte (oggi «[Price to be confirmed]»);
- tempi di traversata dei transfer;
- numero WhatsApp;
- bagno e doccia a bordo;
- lingue parlate a bordo, nome dello skipper, ritratti di equipaggio e skipper;
- testi di Chi siamo e della flotta, da scrivere insieme;
- foto dei luoghi: Forio, Punta Imperatore, Sorgeto, Cartaromana, Lacco Ameno, San Montano, Furore, Ventotene;
- regole 2027 della Coppa America e quali esperienze abbinare;
- dati societari per il piè di pagina (ragione sociale, sede, P.IVA), privacy e cookie policy;
- pagamenti su Wix (acconto del 30% gestito a mano), piano premium e dominio.
