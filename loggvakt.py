import csv
from datetime import datetime
from pathlib import Path

tidigare_anstallda = ["marcus"]
dagpersonal = ["anna", "erik", "sara", "johan", "linda"]
nattpersonal = ["karin", "ahmed", "sofia"]

def kontrollera_logg(logg):
    larm = []
    dorr = logg["dorr_anvandare"].lower()
    inlogg = logg["inloggnings_anvandare"].lower()
    t1 = datetime.strptime(logg["dorr_tid"], "%H:%M")

    if dorr == "unknown":
        larm.append(f"LARM: Okänt passerkort vid dörren kl {logg['dorr_tid']}!")

    if dorr in tidigare_anstallda or inlogg in tidigare_anstallda:
        larm.append(f"LARM: Tidigare anställd ({dorr}/{inlogg}) i systemet kl {logg['dorr_tid']}!")

    if dorr in dagpersonal and t1.hour < 6:
        larm.append(f"LARM: Dagpersonal ({dorr}) öppnade dörren på natten kl {logg['dorr_tid']}!")

    if logg["inloggnings_tid"] == "none":
        larm.append(f"LARM: {dorr} öppnade dörren kl {logg['dorr_tid']} utan att logga in!")
    else:
        if dorr != inlogg:
            larm.append(f"LARM: {dorr} öppnade dörren, men {inlogg} loggade in kl {logg['dorr_tid']}!")

        t2 = datetime.strptime(logg["inloggnings_tid"], "%H:%M")
        minuter = (t2 - t1).total_seconds() / 60

        if minuter > 3:
            larm.append(f"LARM: {dorr} loggade in efter {int(minuter)} min (max 3 min) kl {logg['dorr_tid']}!")

    return larm

if __name__ == "__main__":
    with open(Path("data/medicin_logg.csv")) as file:
        for rad in csv.DictReader(file):
            for meddelande in kontrollera_logg(rad):
                print(meddelande)