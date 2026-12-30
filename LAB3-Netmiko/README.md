
# Network Expert – Lab 3: Configuratie via Netmiko

## Omgeving

- Opleiding: Toegepaste Informatica – PXL
- Vak: Network Expert
- Lab: Lab 3 – Configuratie via Netmiko
- Fysieke infrastructuur: tafel 7
- Virtuele oefenomgeving: DEVASC-LABVM en Cisco CSR1000v
- Git-branch: LAB-3

## 1. Doelstelling

Met Python en Netmiko netwerkconfiguraties voorbereiden,
netwerktoestellen controleren, automatische tests uitvoeren
en netwerkinformatie verzamelen.

## 2. Projectbestanden

| Bestand | Functie |
|---|---|
| lab3-R1.py | Preview van routerconfiguratie tafel 7 |
| lab3-SW1.py | Preview van switchconfiguratie tafel 7 |
| lab3-verificatie.py | Configuratie en routerstatus opvragen |
| lab3-tests.py | Vier Netmiko-unit tests op CSR1000v |
| lab3-offline-tests.py | Zeven tests op Lab 1-referentiebestanden |
| lab3-config-tests.py | Zeven tests op gegenereerde Lab 3-commando's |
| lab3-discovery.py | CDP-, LLDP-, ARP- en interfacegegevens opvragen |

## 3. Testomgeving

DEVASC-LABVM:
- IP-adres: 192.168.56.102

Cisco CSR1000v:
- Hostname: CSR1kv
- IP-adres: 192.168.56.101
- Interface: GigabitEthernet1

De virtuele CSR1000v is niet dezelfde router als
de fysieke PXL-router van tafel 7.

## 4. Configuratiescripts

De scripts lab3-R1.py en lab3-SW1.py genereren een
voorbeeldconfiguratie voor de fysieke infrastructuur.

Ze zijn voorlopig alleen previews:
- Geen SSH-verbinding
- Geen configuratiewijzigingen
- Niet uitgevoerd op de fysieke PXL-toestellen

De routerconfiguratie bevat onder andere VLAN-subinterfaces,
IP-adressen, OSPF en ACL's.

De switchconfiguratie bevat VLAN's, accesspoorten,
trunkpoorten en managementinstellingen.

## 5. Verificatie

Het script lab3-verificatie.py werd succesvol getest
op de virtuele CSR1000v.

Resultaten:
- SSH-verbinding geslaagd
- Interface-informatie opgehaald
- Routinginformatie opgehaald
- OSPF-status opgevraagd
- Running-config lokaal opgeslagen

## 6. Automated Testing

Uitgevoerde lokale tests:

| Testgroep | Resultaat |
|---|---|
| CSR1000v Netmiko-tests | 4/4 geslaagd |
| Lab 1-referentietests | 7/7 geslaagd |
| Lab 3-configuratietests | 7/7 geslaagd |
| Totaal | 18/18 geslaagd |

De tests tonen aan dat de scripts en gecontroleerde
configuratiegegevens aan de geschreven controles voldoen.

Ze bewijzen niet dat de volledige Lab 3-configuratie
op de fysieke netwerktoestellen werkt.

## 7. Network Discovery

Network Discovery werd uitgevoerd via Netmiko.

Resultaten:
- CDP: niet ingeschakeld
- LLDP: niet ingeschakeld
- ARP: drie vermeldingen
- GigabitEthernet1: up/up

Er werden geen configuratiewijzigingen uitgevoerd.

## 8. Nog uit te voeren op PXL

- SSH-toegang tot fysieke router en switch controleren
- Bestaande configuratie en bekabeling controleren
- OSPF-process 7 uit Lab 1 vergelijken met process 10 uit Lab 3
- Configuratiecommando's en ACL's vooraf beoordelen
- Switchpoort Gi1/0/23 en trunkverbindingen controleren
- Router- en switchconfiguratie via Netmiko toepassen
  wanneer dit veilig en toegestaan is
- OSPF, routing, ACL's en VLAN's daadwerkelijk testen
- Testresultaten en bewijzen documenteren

## 9. Veiligheid

- Geen wachtwoorden of API-sleutels in Git
- Routerback-ups buiten de repository bewaren
- Geen configuratie op de CSR1000v wijzigen
- Bestaande fysieke PXL-configuratie niet overschrijven
  zonder voorafgaande controle

## 10. Uitvoering

De scripts kunnen worden uitgevoerd vanuit
de hoofdmap van de repository.

```bash
python3 Netmiko-LAB3/lab3-R1.py
python3 Netmiko-LAB3/lab3-SW1.py
python3 Netmiko-LAB3/lab3-verificatie.py
python3 Netmiko-LAB3/lab3-tests.py
python3 Netmiko-LAB3/lab3-offline-tests.py
python3 Netmiko-LAB3/lab3-config-tests.py
python3 Netmiko-LAB3/lab3-discovery.py
```

De offline referentietests vereisen de Lab 1-configuratiebestanden
in ~/network-expert-referenties/lab1-tafel7/.

De Netmiko-scripts vereisen toegang tot de oefenrouter.

## 11. Echte configuratie via Netmiko

Naast de configuratiepreviews werd een echte configuratietest
uitgevoerd op de virtuele Cisco CSR1000v.

Script: lab3-netmiko-config-test.py

### Uitgevoerde procedure

1. Via Netmiko verbinding gemaakt met 192.168.56.101.
2. Hostname en managementinterface gecontroleerd.
3. Running-config lokaal geback-upt.
4. Via send_config_set() Loopback307 aangemaakt.
5. Beschrijving LAB3_NETMIKO_TEST toegevoegd.
6. Configuratie via show running-config bevestigd.
7. Loopback307 via Netmiko verwijderd.
8. Verwijdering onafhankelijk via SSH gecontroleerd.

### Resultaten

- SSH-verbinding: PASS
- Configuratie toepassen: PASS
- Configuratie verifiëren: PASS
- Configuratie terugdraaien: PASS
- GigabitEthernet1 192.168.56.101: up/up
- NETCONF: ingeschakeld gebleven
- RESTCONF: ingeschakeld gebleven
- Loopback307: succesvol verwijderd

### Script uitvoeren

python3 Netmiko-LAB3/lab3-netmiko-config-test.py

LET OP: Dit script voert echte configuratiewijzigingen uit
op de virtuele CSR1000v en probeert die terug te draaien.

De volledige router- en switchconfiguratie voor tafel 7
is nog niet op de fysieke PXL-toestellen toegepast.

Er werd geen write memory uitgevoerd.
De back-up staat buiten de Git-repository.
