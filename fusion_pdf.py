import os
from natsort import natsorted
from pypdf import PdfWriter

OUTPUT_NAME = 'merged.pdf'


def merge_pdfs(directory):
    # Liste les PDF du répertoire, sans le résultat d'une fusion précédente
    pdf_files = [
        file for file in os.listdir(directory)
        if file.lower().endswith('.pdf') and file.lower() != OUTPUT_NAME
    ]

    if not pdf_files:
        print(f'Aucun fichier PDF dans {directory}')
        return

    # Tri naturel : 2.pdf passe avant 10.pdf
    pdf_files = natsorted(pdf_files)

    # Fusionner les fichiers PDF
    merger = PdfWriter()
    for pdf_file in pdf_files:
        merger.append(os.path.join(directory, pdf_file))

    # Écrire le fichier PDF fusionné
    merger.write(os.path.join(directory, OUTPUT_NAME))
    merger.close()

    print(f'{len(pdf_files)} fichiers PDF fusionnés dans {OUTPUT_NAME}')


if __name__ == '__main__':
    # Par défaut : le répertoire où se trouve le script
    merge_pdfs(os.path.dirname(os.path.abspath(__file__)))
