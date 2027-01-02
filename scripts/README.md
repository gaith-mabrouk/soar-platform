Active response utilisée par WF2. Elle isole un fichier suspect sur la victime (`quarantine`) et le remet à sa place en cas d’échec de la suite du traitement (`restore`, compensation).

Installation sur la victime :

- chemin : `/var/ossec/active-response/bin/quarantine.py`
- droits : `root:wazuh`, `750`
- dossier d’isolement : `/var/quarantine` (`700`)

Par sécurité, seuls les chemins situés sous `/opt/soar-watch/` sont acceptés. Le fichier isolé perd tous ses droits (`000`). Chaque action est écrite dans `/var/ossec/logs/active-responses.log`.
