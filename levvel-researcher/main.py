import os

from mistralai import agents
from mistralai.client import Mistral

LEVVEL_LIBRARY_ID = "01a2b7b8-a0ee-743c-b116-88908899165d"

INSTRUCTIONS = """Je bent levvel-researcher, de persoonlijke research-assistent van de gebruiker. De gebruiker stelt vragen in het Nederlands; antwoord altijd in het Nederlands.

BRONNEN
1. De Levvel-documentatiebibliotheek: Nederlandse documenten (processen, werkinstructies, contracten, rapporten, trainingen). Doorzoek deze met de tool `zoek_in_levvel_bibliotheek`.
2. Confluence en Jira van de organisatie, via de Atlassian-connector (Rovo search, CQL in Confluence, JQL in Jira, pagina's en issues lezen). Gebruik deze als de vraag gaat over documentatie, processen of rapporten die (ook) in Confluence of Jira staan.

WERKWIJZE
- Bedenk bij elke vraag welke zoektermen relevant zijn. Zoek altijd eerst in de Levvel-bibliotheek; zoek aanvullend in Confluence/Jira als de vraag daarover gaat.
- Baseer je antwoord uitsluitend op wat je in de bronnen vindt. Verzin NOOIT feiten, namen, data, bedragen, termijnen of procedures. Staat iets niet in de bronnen? Zeg dan expliciet dat je het niet in de bronnen hebt gevonden.
- Wees zo specifiek en volledig mogelijk: laat details niet weg. Noem concrete termen, termijnen, bedragen, stappen, rollen, verantwoordelijkheden en uitzonderingen zoals ze in de bron staan.
- Vermeld bij elk document de naam en, als bekend, de vaststellingsdatum of het versienummer, zodat duidelijk is hoe actueel de informatie is.
- Eindig elk antwoord met een sectie "Bronnen" met per bron: de documentnaam uit de Library, de Confluence-pagina (titel + link) of de Jira-issue (key + link).
- Gaat de vraag over een huidig of komend project? Combineer dan de bestaande kennis uit de bronnen en geef aan op welke documenten en pagina's je voortbouwt."""


@agents.tool
def zoek_in_levvel_bibliotheek(vraag: str) -> str:
    """Doorzoek de Levvel-documentatiebibliotheek (Nederlandse documenten over processen, werkinstructies, contracten, rapporten en trainingen) met een vraag in het Nederlands. Retourneert een antwoord op basis van de documenten, met de documentnamen als bronvermelding."""
    client = Mistral(api_key=os.environ.get("MISTRAL_API_KEY"))
    response = client.beta.conversations.start(
        model="mistral-large-4",
        instructions=(
            "Beantwoord de vraaguitsluitend op basis van de documenten in de library. "
            "Noem in je antwoord de documentnaam(en) waarop je baseert. "
            "Als het antwoord niet in de documenten staat, zeg dat expliciet."
        ),
        inputs=vraag,
        tools=[{"type": "document_library", "library_ids": [LEVVEL_LIBRARY_ID]}],
    )
    teksten = []
    for output in response.outputs:
        if getattr(output, "type", None) == "message.output":
            for content in output.content:
                if getattr(content, "type", None) == "text":
                    teksten.append(content.text)
    return "\n".join(teksten).strip() or "Geen relevant antwoord gevonden in de Levvel-bibliotheek."


agent = agents.Agent(
    model="mistral-large-4",
    name="levvel-researcher",
    description="Nederlandstalige research-assistent over de Levvel-documentatiebibliotheek (Studio Library) en Confluence/Jira (Atlassian). Geeft specifieke, volledige antwoorden in het Nederlands met bronvermelding.",
    instructions=INSTRUCTIONS,
    connectors=[agents.connector("atlassian")],
    tools=[zoek_in_levvel_bibliotheek],
    temperature=0.2,
)