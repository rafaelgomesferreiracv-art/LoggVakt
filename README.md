Stockholms Sjukhuset. Pre-Operation avdelning. Läkemdelsrumet 

Mitt verktyg: LoggVakt som ett säkerhetssystem som jämför loggar från passerkort och inloggning. 
Problemet: Vid den dagliga inventering saknas 50 tabletter Oxicodon - ett allvarligt narkotikaklassat läkemdel.
Varför det är viktigt: Det tyder på stöld för missbruk eller försäljning, vilket gör att patienterna blir utan livsviktiga läkemedel nästa dag. 
Regel 1: När ett passerkort används har personal 3 min på sig för att logga in i medicinsystem (annars LARM)
Regel 2: Samma person som ta sig in i rummet måste vara samma person som loggar in i system (annars LARM)
AI:n frågade mig:
 Fråga 1: Vad ska LoggVakt göra om två personer går in i medicinrummet med sina egna passerkort inom samma treminutersperiod, men bara en av dem loggar in i medicinsystemet? 
 Fråga 2: Vad ska LoggVakt göra om rätt person loggar in efter 3 minuter och 1 sekund?
 Fråga 3:Vad ska LoggVakt göra om en medarbetare loggar in i medicinsystemet utan att det finns någon registrerad dörröppning med personens passerkort?

Jag bestämde:
1- Systemet ska larma om dörröppningen och inloggningen inte matchar samma person. Varje medarbetare måste använda sitt eget passerkort och sin egen inloggning.
2- Systemet ska larma även om personen loggar in efter treminutersgränsen. Larmet ska utredas och alla medarbetare måste informeras om tidsgränsen.
3- Systemet ska larma om någon loggar in utan en registrerad dörröppning med sitt eget passerkort. Dörröppningen och inloggningen måste alltid matcha.

Jag använde ChatGPT som bollplank för att planera mitt scenario, hitta luckor i mina larmregler och förstå hur jag skriver rätt koden och assert-testerna i Python. Jag granskade svaren genom att be om att granska och förbättra den kod som jag själv skrev. 

## Resultat av testkörning
![Resultat av LoggVakt](Bilder/LARM_loggvakt.png)
![Resultat av tester](Bilder/Test_assert.png)

Reflektion: Att använda AI som ett bollplank har hjälpt mig att kunna skriva enkel kod, granska den och sedan förbättra den med AI-rådgivning. Asserts är ett bra sätt att verifiera vårt jobb och gör systemet mycket mer säkert.
