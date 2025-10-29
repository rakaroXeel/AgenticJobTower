from pydantic import BaseModel, Field, validator
from typing import List, Literal, Optional

# Tipo per i livelli di conoscenza standardizzati
KnowledgeLevel = Literal["Base", "Intermedio", "Avanzato", "Esperto"]


class Technology(BaseModel):
    tech_name: str = Field(..., description="Nome della tecnologia richiesta", examples=["Python", "React", "Docker"])
    knowledge_level: KnowledgeLevel = Field(..., description="Livello di conoscenza richiesto per la tecnologia")


class ProgrammingLanguage(BaseModel):
    language_name: str = Field(..., description="Nome del linguaggio di programmazione richiesto", examples=["Python", "JavaScript", "Java"])
    knowledge_level: KnowledgeLevel = Field(..., description="Livello di conoscenza del linguaggio")


class AITool(BaseModel):
    tech_name: str = Field(..., description="Nome della tecnologia o strumento AI", examples=["TensorFlow", "PyTorch", "OpenAI GPT"])
    knowledge_level: KnowledgeLevel = Field(..., description="Livello di conoscenza richiesto per la tecnologia AI")


class EducationTitle(BaseModel):
    title_name: str = Field(..., description="Nome del titolo di studio", examples=["Laurea in Informatica", "Diploma di Perito Informatico"])
    required: bool = Field(..., description="Indica se il titolo è necessario o facoltativo")


class Language(BaseModel):
    language_name: str = Field(..., description="Nome della lingua", examples=["Italiano", "Inglese", "Francese"])
    knowledge_level: KnowledgeLevel = Field(..., description="Livello di conoscenza richiesto della lingua")


class RALDetails(BaseModel):
    min_ral: int = Field(..., description="Retribuzione annuale lorda minima proposta", examples=[35000, 40000, 45000])
    max_ral: int = Field(..., description="Retribuzione annuale lorda massima proposta", examples=[45000, 50000, 55000])
    Benefits: List[str] = Field(default_factory=list, description="Lista dei benefit aggiuntivi offerti", examples=[["Buoni pasto", "Assicurazione sanitaria", "Smart working"]])

    @validator('min_ral')
    def validate_min_ral(cls, v):
        if v <= 0:
            raise ValueError('min_ral deve essere maggiore di 0')
        return v

    @validator('max_ral')
    def validate_max_ral(cls, v):
        if v <= 0:
            raise ValueError('max_ral deve essere maggiore di 0')
        return v

    @validator('max_ral')
    def validate_ral_range(cls, v, values):
        if 'min_ral' in values and v < values['min_ral']:
            raise ValueError('max_ral deve essere maggiore o uguale a min_ral')
        return v


class JobRequirements(BaseModel):
    lingue: List[Language] = Field(default_factory=list, description="Lingue richieste per la posizione offerta con livello di conoscenza", examples=[[{"language_name": "Italiano", "knowledge_level": "Avanzato"}, {"language_name": "Inglese", "knowledge_level": "Intermedio"}]])
    tecnologie_utilizzate: List[Technology] = Field(default_factory=list, description="Lista delle tecnologie richieste con nome e livello di conoscenza")
    titoli_di_studio: List[EducationTitle] = Field(default_factory=list, description="Lista dei titoli di studio richiesti con indicazione se necessari o facoltativi")
    settore: str = Field(..., description="Settore della posizione", examples=["Informatica", "Finanza", "Sanità"])
    certificazioni: List[str] = Field(default_factory=list, description="Lista delle certificazioni richieste o consigliate", examples=[["AWS Certified", "PMP", "Google Analytics"]])
    competenze_tecniche: List[str] = Field(default_factory=list, description="Lista delle competenze tecniche richieste", examples=[["Problem Solving", "Team Leadership", "Project Management"]])
    linguaggi_programmazione: List[ProgrammingLanguage] = Field(default_factory=list, description="Lista dei linguaggi di programmazione richiesti e il livello di conoscenza necessario")
    livello_seniority: Literal["Junior", "Middle", "Senior"] = Field(..., description="Livello di seniority richiesto")
    zona_geografica: str = Field(..., description="Zona geografica della posizione", examples=["Milano", "Roma", "Torino"])
    tipo_posizione: Literal["Remoto", "Ibrido", "In Presenza"] = Field(..., description="Modalità di lavoro")
    tecnologie_ai: List[AITool] = Field(default_factory=list, description="Tecnologie e strumenti AI richiesti con livello di conoscenza")
    anni_esperienza_richiesti: Optional[int] = Field(None, description="Anni di esperienza richiesti per la posizione", examples=[2, 5, 10])
    soft_skills: List[str] = Field(default_factory=list, description="Lista delle competenze trasversali richieste", examples=[["Comunicazione", "Leadership", "Teamwork"]])
    job_activities: List[str] = Field(default_factory=list, description="Array di stringhe che contiene le mansioni descritte", examples=[["Sviluppo applicazioni web", "Gestione database", "Analisi dei requisiti"]])
    contract_type: str = Field(..., description="Tipo di contratto offerto", examples=["Indeterminato", "Determinato", "Stage", "Apprendistato", "Partita IVA"])
    total_weekly_hours: int = Field(..., description="Ore totali settimanali richieste", examples=[20, 30, 40, 50])
    ral_proposta: Optional[RALDetails] = Field(None, description="Dettagli sulla retribuzione annuale lorda e i benefit offerti")
