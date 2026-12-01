# SEAL Hugo-demo

Dit is de Hugo-bron voor de vernieuwde SEAL-website. De gegenereerde website staat in de hoofdmap en in `pages/`, `images/seal-demo/`, `styles/` en `scripts/`.

## Lokaal bekijken

Gebruik Hugo Extended 0.169.0 of nieuwer en voer vanuit deze map uit:

```sh
hugo server
```

Open daarna de lokale URL die Hugo toont. Met `hugo` maak je een statische build in `public/`. De inhoud staat in `content/` en `data/`; afbeeldingen, CSS en JavaScript staan in `static/`. De SEAL-opmaak gebruikt eigen templates in `layouts/`.

De meegeleverde themabasis is afkomstig van [Roxo Hugo](https://github.com/sitepins/roxo-hugo), revisie `53e7b02dd935386eec9693a0d7ad6e55796fadc4`. De MIT-licentie staat in `themes/roxo-hugo/LICENSE`.

## Statische website bijwerken

Installeer Hugo Extended en Python 3 en voer vanuit de hoofdmap van de repository uit:

```sh
python3 hugo-demo/scripts/build-static.py
```

Controleer en commit de gegenereerde bestanden samen met wijzigingen aan de Hugo-bron. Bestaande bestanden buiten de gegenereerde website blijven behouden.

## Voor ingebruikname

- Controleer de GitHub Pages-instellingen en het domein: de repository meldde bij controle dat Pages niet actief is en `www.seal.nl` gaf een 404. De bestanden alleen activeren geen hosting.
- Controleer de inschrijflink: de aangeleverde Microsoft Forms-link is eerder als cursistenformulier aangeduid en staat in dit voorstel bij medewerkers. Microsoft Forms meldde tijdens de controle dat het formulier momenteel niet kan worden beantwoord.
- Het contactadres op de website is `seal@scouting-olav.nl`.
