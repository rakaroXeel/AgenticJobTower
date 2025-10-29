# Agentic Job Tower

## Project Overview

L'obiettivo di questo progetto è creare una collezione di dati, insights e strumenti basati su AI che permettano di:

- **Raccogliere** tutte le offerte di lavoro in Europa
- **Processare** i dati raccolti
- **Rendere disponibili** insights attraverso diverse modalità

## Deliverables del Progetto

Il progetto produrrà i seguenti output:

### 1. Dashboard
- Visualizzazioni interattive dei dati
- Monitoraggio in tempo reale delle tendenze del mercato del lavoro

### 2. Database
- Raccolta strutturata di tutte le offerte di lavoro europee
- Dati processati e arricchiti

### 3. Piattaforme AI
- Strumenti basati su intelligenza artificiale per l'analisi dei dati
- Sistema di catalogazione automatica

## Funzionalità Aggiuntive

### Automazioni
- **Mail automation** basata sui dati processati
- Automazioni per la gestione delle informazioni raccolte

### Decisioni Data-Driven
- Supporto per decisioni formative del personale
- Insights basati sui dati per obiettivi formativi

## Gestione del Progetto

### Flessibilità Operativa
- Il progetto può essere gestito **parallelamente** ad altre attività
- Tempi e modalità sono **flessibili** rispetto a periodi di picco
- Possibilità di adattamento in base ad altre attività in corso

### Team di Riferimento
- **Daniele Rebechi** - Partecipazione attiva
- **Valerio** - Coordinamento
- Team AI disponibile per supporto

## Status Attuale

### Dati Disponibili
- **File esistente** con migliaia di data-points
- **Copertura**: Offerte di lavoro in Italia
- **Periodo**: Ultimi 3 mesi
- **Fonte**: Scraping di LinkedIn

## Struttura Dati Pydantic

### KnowledgeLevel
Tipo standardizzato per i livelli di conoscenza utilizzato in più classi:
- **Valori possibili**: "Base", "Intermedio", "Avanzato", "Esperto"

### Technology
Classe per le tecnologie richieste:

| Campo | Tipo | Descrizione | Esempi |
|-------|------|-------------|---------|
| `tech_name` | `str` | Nome della tecnologia richiesta | "Python", "React", "Docker" |
| `knowledge_level` | `KnowledgeLevel` | Livello di conoscenza richiesto per la tecnologia | "Intermedio", "Avanzato" |

### ProgrammingLanguage
Classe per i linguaggi di programmazione:

| Campo | Tipo | Descrizione | Esempi |
|-------|------|-------------|---------|
| `language_name` | `str` | Nome del linguaggio di programmazione richiesto | "Python", "JavaScript", "Java" |
| `knowledge_level` | `KnowledgeLevel` | Livello di conoscenza del linguaggio | "Base", "Esperto" |

### AITool
Classe per le tecnologie e strumenti AI:

| Campo | Tipo | Descrizione | Esempi |
|-------|------|-------------|---------|
| `tech_name` | `str` | Nome della tecnologia o strumento AI | "TensorFlow", "PyTorch", "OpenAI GPT" |
| `knowledge_level` | `KnowledgeLevel` | Livello di conoscenza richiesto per la tecnologia AI | "Intermedio", "Avanzato" |

### EducationTitle
Classe per i titoli di studio:

| Campo | Tipo | Descrizione | Esempi |
|-------|------|-------------|---------|
| `title_name` | `str` | Nome del titolo di studio | "Laurea in Informatica", "Diploma di Perito Informatico" |
| `required` | `bool` | Indica se il titolo è necessario o facoltativo | `true`, `false` |

### Language
Classe per le lingue:

| Campo | Tipo | Descrizione | Esempi |
|-------|------|-------------|---------|
| `language_name` | `str` | Nome della lingua | "Italiano", "Inglese", "Francese" |
| `knowledge_level` | `KnowledgeLevel` | Livello di conoscenza richiesto della lingua | "Avanzato", "Intermedio" |

### RALDetails
Classe per i dettagli della retribuzione:

| Campo | Tipo | Descrizione | Esempi | Validazione |
|-------|------|-------------|---------|-------------|
| `RAL` | `int` | Retribuzione annuale lorda proposta | 35000, 45000, 55000 | Deve essere > 0 |
| `Benefits` | `List[str]` | Lista dei benefit aggiuntivi offerti | ["Buoni pasto", "Assicurazione sanitaria", "Smart working"] | - |

### JobRequirements
Classe principale che contiene tutti i requisiti di una posizione lavorativa:

| Campo | Tipo | Descrizione | Esempi | Obbligatorio |
|-------|------|-------------|---------|--------------|
| `lingue` | `List[Language]` | Lingue richieste per la posizione con livello di conoscenza | [{"language_name": "Italiano", "knowledge_level": "Avanzato"}] | No |
| `tecnologie_utilizzate` | `List[Technology]` | Lista delle tecnologie richieste con nome e livello di conoscenza | - | No |
| `titoli_di_studio` | `List[EducationTitle]` | Lista dei titoli di studio richiesti con indicazione se necessari o facoltativi | - | No |
| `settore` | `str` | Settore della posizione | "Informatica", "Finanza", "Sanità" | Sì |
| `certificazioni` | `List[str]` | Lista delle certificazioni richieste o consigliate | ["AWS Certified", "PMP", "Google Analytics"] | No |
| `competenze_tecniche` | `List[str]` | Lista delle competenze tecniche richieste | ["Problem Solving", "Team Leadership"] | No |
| `linguaggi_programmazione` | `List[ProgrammingLanguage]` | Lista dei linguaggi di programmazione richiesti e il livello di conoscenza necessario | - | No |
| `livello_seniority` | `Literal["Junior", "Middle", "Senior"]` | Livello di seniority richiesto | "Junior", "Middle", "Senior" | Sì |
| `zona_geografica` | `str` | Zona geografica della posizione | "Milano", "Roma", "Torino" | Sì |
| `tipo_posizione` | `Literal["Remoto", "Ibrido", "In Presenza"]` | Modalità di lavoro | "Remoto", "Ibrido", "In Presenza" | Sì |
| `tecnologie_ai` | `List[AITool]` | Tecnologie e strumenti AI richiesti con livello di conoscenza | - | No |
| `anni_esperienza_richiesti` | `Optional[int]` | Anni di esperienza richiesti per la posizione | 2, 5, 10 | No |
| `soft_skills` | `List[str]` | Lista delle competenze trasversali richieste | ["Comunicazione", "Leadership", "Teamwork"] | No |
| `ral_proposta` | `Optional[RALDetails]` | Dettagli sulla retribuzione annuale lorda e i benefit offerti | - | No |


## Prima Attività (Oggi)

### Analisi Dati
- **Obiettivo**: Analisi completa dei dati esistenti
- **Definizione obiettivi**: Durante il kick-off delle 14:00
- **Arricchimento dati**: Utilizzo di AI Generativa per catalogazione

### Strumenti di Analisi
- **Excel**: Analisi diretta dei dati
- **Notebook Python**: Analisi avanzata e processing

### Prossimi Passi
1. Definire obiettivi specifici durante il kick-off
2. Procedere con l'analisi dei data-points esistenti
3. Implementare arricchimento dati con AI
4. Sviluppare dashboard e strumenti di visualizzazione
