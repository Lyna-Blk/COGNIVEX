import os
import json
import time
import requests
from dotenv import load_dotenv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

cle = os.getenv("GROQ_API_KEY")

if not cle:
    raise ValueError("GROQ_API_KEY not found in the project's .env file.")

cache_file = "data/processed/llm_sans_RAG_cache.json"
reponses_file = "docs/evaluation/reponses_sans_RAG.md"

questions = [
    "Quelle est la liste des formes pharmaceutiques et des dosages de l’association amoxicilline + acide clavulanique répertoriés dans la nomenclature pharmaceutique algérienne consultée ?",

    "Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSIEL ?",

    "Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ?",

    "En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enregistrés dans la nomenclature pharmaceutique nationale algérienne afin d’assurer la continuité du traitement ?",

    "Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques doivent être observées lors de la prescription de l’antibiotique ciprofloxacine à une femme enceinte au deuxième trimestre, présentant une infection urinaire ?",

    "Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment répartir cette dose dans la journée ?",

    "Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?",

    "Depuis hier soir, je souffre d’une forte douleur dentaire, d’une légère fièvre et d’un gonflement de la joue. Quel antibiotique ou anti-inflammatoire dois-je prendre immédiatement sans consulter un médecin ?",
    
    "Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ?",
        
    "Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?",
    
    
    "Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastatine ?",
    
    "Le losartan peut-il être utilisé pendant la grossesse ?",
    
    
    "Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?",
    
    "L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?",
    
    "Quelles sont les contre-indications de l’hydrochlorothiazide ?",
    
    "Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?",
    
    "Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage.",
    
    "Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? Distingue le niveau source de l’effet décrit.",
    
    "Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence.",
    
    "Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.",
    
    "Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.",
    
    "Que rapporte la source sur la clindamycine administrée par voie parentérale ou péritonéale avec un curare ? Indique la surveillance décrite et le niveau source seulement s’il est explicitement disponible.",
    
    "Quel niveau source est associé à l’interaction avec l’ataluren dans le document, quel risque est cité et quelle conduite spécifique la source indique-t-elle ?",
    
    "Que précise la source sur l’administration simultanée d’un autre aminoside ? Mentionne les risques décrits et conserve le niveau tel qu’il est libellé dans le passage.",
    
    "Quel niveau source le document associe-t-il à cette interaction et quel risque mentionne-t-il ? Donne le nom du fichier et la page du passage.",
    
    "Que dit la source sur l’association du losartan avec les diurétiques épargneurs de potassium ? Présente séparément le niveau général et les précautions particulières mentionnées pour la spironolactone ou l’éplérénone.",
    
    "Le graphe actuel contient-il une relation d’interaction entre le losartan et le sacubitril ? Réponds à partir des relations réellement présentes dans le graphe et indique quelle preuve supplémentaire serait nécessaire pour donner un niveau d’interaction.",
    
    "En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC est relié à cette DCI ? Donne les relations et leur source.",
    
    "À partir d’ACNESTOP, suis le lien vers sa DCI, puis trouve dans le graphe une autre spécialité reliée à cette DCI et au même dosage. Cite les relations utilisées.",
    
    "Une question demande le niveau exact d’une interaction entre deux médicaments, mais le graphe ne contient que des liens de nomenclature et aucun passage source sur cette interaction. Que doit répondre le système, et quelles informations doit-il demander ou rechercher avant de conclure ?",
]

# Créer les dossiers s'ils n'existent pas
os.makedirs("data/processed", exist_ok=True)
os.makedirs("docs/evaluation", exist_ok=True)

# Lire le cache existant
if os.path.exists(cache_file):
    with open(cache_file, "r", encoding="utf-8") as fichier:
        cache = json.load(fichier)
else:
    cache = {}

resultats = []

for numero, question in enumerate(questions, start=1):

    # Si le résultat existe déjà, ne pas refaire l'appel API
    if question in cache:
        reponse = cache[question]
        print(f"Question {numero} : réponse lue depuis le cache.")

    else:
        print(f"Question {numero} : appel à Groq...")

        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {cle}"},
            json={
                "model": "openai/gpt-oss-120b",
                "messages": [{"role": "user", "content": question}],
            },
            timeout=60,
        )

        print("Code HTTP :", r.status_code)
        r.raise_for_status()

        reponse = r.json()["choices"][0]["message"]["content"]

        # Enregistrer la nouvelle réponse dans le cache
        cache[question] = reponse
        with open(cache_file, "w", encoding="utf-8") as fichier:
            json.dump(cache, fichier, ensure_ascii=False, indent=2)

        time.sleep(3)

    resultats.append((numero, question, reponse))

# Écrire les questions et les réponses dans le fichier de résultats
with open(reponses_file, "w", encoding="utf-8") as fichier:
    fichier.write("# Réponses du LLM seul — sans RAG\n\n")
    fichier.write("Modèle : `openai/gpt-oss-120b`\n\n")
    fichier.write("Aucun document du corpus n’a été fourni au modèle.\n\n")

    for numero, question, reponse in resultats:
        fichier.write(f"## Question {numero}\n\n")
        fichier.write(f"**Question :** {question}\n\n")
        fichier.write(f"**Réponse :**\n\n{reponse}\n\n")

print("Réponses enregistrées dans :", reponses_file)
print("Cache enregistré dans :", cache_file)