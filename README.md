# Fusion de fichiers PDF

Script Python qui fusionne tous les PDF d'un dossier en un seul fichier `merged.pdf`.

- Tri naturel des noms : `2.pdf` passe avant `10.pdf`
- Peut être relancé : l'ancien `merged.pdf` n'est pas repris dans la fusion

## Utilisation

```bash
pip install pypdf natsort
python fusion_pdf.py
```

1. Copier `fusion_pdf.py` dans le dossier qui contient les PDF.
2. Nommer les fichiers dans l'ordre voulu (`1.pdf`, `2.pdf`…).
3. Lancer le script : `merged.pdf` est créé dans le même dossier.
