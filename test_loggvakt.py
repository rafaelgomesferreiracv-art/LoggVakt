from loggvakt import kontrollera_logg

# 1. Allt fungerar som vanligt (Anna, 1 min)
assert kontrollera_logg({"dorr_tid": "08:15", "dorr_anvandare": "anna", "inloggnings_tid": "08:16", "inloggnings_anvandare": "anna"}) == []

# 2. Något ska ge larm (Okänt kort + Marcus)
assert len(kontrollera_logg({"dorr_tid": "02:14", "dorr_anvandare": "unknown", "inloggnings_tid": "02:19", "inloggnings_anvandare": "marcus"})) > 0

# 3. Något ska inte ge larm (Karin på natten)
assert kontrollera_logg({"dorr_tid": "00:45", "dorr_anvandare": "karin", "inloggnings_tid": "00:46", "inloggnings_anvandare": "karin"}) == []

# 4. Precis på gränsen (3 min = okej, 4 min = larm)
assert kontrollera_logg({"dorr_tid": "10:00", "dorr_anvandare": "erik", "inloggnings_tid": "10:03", "inloggnings_anvandare": "erik"}) == []
assert len(kontrollera_logg({"dorr_tid": "10:00", "dorr_anvandare": "erik", "inloggnings_tid": "10:04", "inloggnings_anvandare": "erik"})) == 1

# 5. Något saknas (Linda loggar inte in / "none")
assert len(kontrollera_logg({"dorr_tid": "15:20", "dorr_anvandare": "linda", "inloggnings_tid": "none", "inloggnings_anvandare": "none"})) == 1

# 6. Ändring i koden (Johan på natten ger larm, men gamla tester funkar)
assert len(kontrollera_logg({"dorr_tid": "01:28", "dorr_anvandare": "johan", "inloggnings_tid": "02:14", "inloggnings_anvandare": "johan"})) == 2

print("Alla tester gick igenom!")