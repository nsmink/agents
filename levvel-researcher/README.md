
# levvel-researcher

Nederlandstalige research-agent (Mistral Agents SDK). Beantwoord vragen in het Nederlands over de Levvel-documentatiebibliotheek (Studio Library `Levvel`) via de tool `zoek_in_levvel_bibliotheek`, en over Confluence/Jira via de `atlassian` connector. Antwoorden zijn specifiek en volledig, met een "Bronnen"-sectie (documentnamen, Confluence-pagina's, Jira-keys); de agent verzint geen feiten.

## Lokaal draaien

Zet `MISTRAL_API_KEY` in `.env` (of exporteer hem), daarna:

    uv run --env-file .env agents chat      # chat lokaal
    uv run --env-file .env agents deploy     # managed deployment in Studio (bouwt de gepushte commit)

## Deployen

Push naar GitHub, run daarna `agents deploy` in deze map. De GitHub connector moet in Studio connected zijn en de Mistral GitHub App op de repo geïnstalleerd. Chat daarna met `agents chat levvel-researcher` of via Vibe Code Web. `.env` is git-ignored.
