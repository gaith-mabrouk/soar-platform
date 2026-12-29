# S1 : force brute SSH (T1110.001)
- Préparation : mot de passe SSH activé sur la victime (faiblesse volontaire), compte testuser
- Attaque : hydra -l testuser -P pass.txt -t 4 ssh://<IP_privée_victime>
- Détection : règles Wazuh 5760 (échec) et 5763 (force brute, niveau 10)
- Résultat : aucun mot de passe trouvé, alerte levée
