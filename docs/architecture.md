# Architecture prévue

```mermaid
flowchart LR
  A[Attaquant] -->|attaques| V["Victime + agent Wazuh"]
  V -->|événements| W["Wazuh SIEM"]
  W -->|alerte S1| S[Shuffle]
  W -->|alerte S2| N[n8n]
  W -->|alerte S3| T["Tracecat + IA"]
  S & N & T <-->|enrichissement| E["Cortex : OTX, AbuseIPDB, VirusTotal"]
  S & N & T -->|cas| H[TheHive]
  H1[Analyste] -->|approbation| S & N & T
  S & N & T -->|ordre de réponse| W
  W -->|active response| V
```
