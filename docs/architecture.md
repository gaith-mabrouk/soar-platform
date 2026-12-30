# Architecture prévue

```mermaid
flowchart LR
  A[Attaquant] -->|attaques| V["Victime + agent Wazuh"]
  V -->|événements| W["Wazuh SIEM"]
  W -->|alertes S1 et S2| S["Shuffle : WF1 et WF2"]
  W -->|alerte S3| T["Tracecat + IA : WF3"]
  S & T <-->|enrichissement| E["Cortex : OTX, AbuseIPDB, VirusTotal"]
  S & T -->|incident| H[TheHive]
  H1[Analyste] -->|approbation| S & T
  S & T -->|ordre de réponse| W
  W -->|active response| V
```
