# Lab 5 – NETCONF in de praktijk (CSR1000v, VirtualBox)

Scripts voor de reeds uitgevoerde onderdelen (3 t/m 6a). Elk oefenscript staat apart.

## Uitvoeren (Windows PowerShell in VS Code)

```powershell
cd 'C:\PXL\Network Expert'
.\.venv\Scripts\python.exe -m pip show ncclient
.\.venv\Scripts\python.exe .\scripts\04c_hostname_lezen.py
```

Plaats de map `scripts` naast de bestaande `.venv`-map.

**Let op:** alle scripts verbinden rechtstreeks vanaf Windows naar `192.168.56.101:830`. Ze vragen interactief om het wachtwoord. `hostkey_verify=False` is alleen voor dit oefenlab. De scripts 05a, 05b, 05c en 06a wijzigen de running-config en dienen bewust en in volgorde uitgevoerd te worden.

`05a_loopback_aanmaken.py` kan opnieuw worden uitgevoerd om de standaard NETCONF `merge` te testen (vraag 9). `05c_loopback_delete.py` een tweede keer uitvoeren illustreert `data-missing` (vraag 10). `05c_loopback_remove.py` werkt ook als de interface ontbreekt.

Opdracht 2 gebeurde handmatig via SSH/NETCONF en heeft geen Python-script.

## Status en bewijs
- Opdracht 2: sessie 24; get-config hostname `CSR1kv`; correct close-session.
- Opdracht 3: sessie 25; 553 capabilities, ietf-interfaces revision 2014-05-08, native revision 2021-07-20.
- Opdracht 4: interface GigabitEthernet1, oper-status up; hostname CSR1kv.
- Opdracht 5: Loopback105 10.50.5.1/24 aangemaakt, gecontroleerd, description gewijzigd, daarna verwijderd; tweede delete gaf data-missing, remove gaf ok.
- Opdracht 6a: hostname veranderd in CSR1kv-NC5; **nog terugzetten naar CSR1kv via 06a_hostname_herstellen.py**.

De originele handleiding gaat uit van de PXL-fysieke router; deze scripts zijn aangepast aan de eigen VirtualBox CSR1000v.
