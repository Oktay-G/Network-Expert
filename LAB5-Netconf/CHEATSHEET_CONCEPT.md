# NETCONF-cheatsheet (concept – samen verder aanvullen)

## Verbinding
- CLI SSH: poort **22**; NETCONF SSH-subsystem: **830**
- VM CSR1000v: `192.168.56.101`; account `student` (wachtwoord niet in bestanden bewaren).
- Windows/VS Code: `.\.venv\Scripts\python.exe .\scripts\<script>.py`
- NETCONF 1.0 framing: `]]>]]>`; client-hello en server-hello, RPC met `message-id`.

## Operaties
- `get-config(source="running", filter=("subtree", FILTER))`: configuratie.
- `get(filter=("subtree", FILTER))`: configuratie en operationele data.
- `edit-config(target="running", config=CONFIG)`: aanpassen; standaard `merge`.
- `nc:operation="delete"`: fout `data-missing` als doel niet bestaat.
- `nc:operation="remove"`: geen fout als doel niet bestaat.

## YANG en voorbeelden
- `ietf-interfaces`, revisie `2014-05-08`: interfaces, `interfaces-state`.
- `Cisco-IOS-XE-native`, revisie `2021-07-20`: `native/hostname`.
- `Cisco-IOS-XE-ospf`, revisie `2021-07-01`: OSPF, nog te behandelen.
- Antwoord bij succes: `<ok/>`; fout: `<rpc-error>`.

## Afgerond
- Handmatige sessie, capabilities, subtree, Loopback aanmaken/wijzigen/verwijderen, hostname wijzigen.

## Nog te doen
- Hostname herstellen, OSPF lezen/bewerken, RPCError-oefeningen, optionele opdrachten en definitieve cheatsheet.
