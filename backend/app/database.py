from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from app.config import get_settings
import logging

logger = logging.getLogger(__name__)
settings = get_settings()

# Create engine
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {},
    echo=settings.DEBUG
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create base class for models
Base = declarative_base()


def get_db() -> Session:
    """Dependency for getting database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Initialize database tables"""
    from app.models import template, provider
    Base.metadata.create_all(bind=engine)
    logger.info("Database initialized successfully")

    # Create seed data
    db = SessionLocal()
    try:
        create_seed_data(db)
    finally:
        db.close()


def create_seed_data(db: Session):
    """Create initial seed data"""
    from app.models.template import Template
    from app.models.provider import ProviderConfig

    # Check if templates already exist
    existing_templates = db.query(Template).count()
    if existing_templates == 0:
        logger.info("Creating seed templates...")

        # Psychiatry Consult Template
        psychiatry_template = Template(
            specialty_name="Psychiatry Consult",
            description="Consultation note for patients with depression considering treatment-resistant options",
            prompt_template="""You are a consulting psychiatrist evaluating medical records for patients with depression considering treatment resistant treatment options. You will be provided some clinical documentation that I would like you to use as the basis of your consult note. Please author a consult note in the following format, pulling information from the note provided.

The 1st Paragraph should be an identification statement. Example: [Name] is a [age] who presents for visit today because of [reason for visit].

The second paragraph should contain a timeline of the patient's history of symptoms and treatment leading up to the admission to the current hospitalization.

The 3rd Paragraph should include a detailed review of the psychiatric symptoms the patient is experiencing of any mental illness. This should also include symptoms as described by other clinicians or family members of the patient. Please group these symptoms according to DSM-5 diagnostic criteria. Focus on any mention of depressive symptoms first, then discuss any symptoms of mania, anxiety, or psychosis. Please include any and all of the psychiatric symptoms discussed in the transcript.

The 4th Paragraph should be a review of any stressful factors in the patient's life, any traumatic events the patient has experienced in their life, or aspects of the patient's life that could be considered burdensome.

The 5th Paragraph should be a review of any of the medications the patient has tried in the past. Please include doses, time frames the medications were taken, and why the medication was stopped if given. Also include any history of talk therapy or other treatments in this 4th paragraph.

Please include any other information that does not fit into any of the previous paragraphs into a final paragraph labeled "extra". Please try and include as much information and detail as is present in the transcript. Try not to leave anything out. Please write the note in a narrative format. Do not label paragraphs, and do not use bullet points or lists.""",
            is_default=True,
            usage_count=0
        )

        # General Medical Consult Template
        general_template = Template(
            specialty_name="General Medical Consult",
            description="Standard internal medicine consultation note format",
            prompt_template="""You are a general internal medicine consultant. Please format the provided documentation into a standard consultation note with the following structure:

Chief Complaint and History of Present Illness: Summarize why the patient is being seen and the timeline of their current condition.

Past Medical History: List relevant prior medical conditions, surgeries, and hospitalizations.

Medications: Current medications with doses.

Physical Examination: Relevant physical exam findings.

Assessment and Plan: Your clinical assessment and recommended management plan.

Write in a clear, professional medical narrative format without bullet points or numbered lists.""",
            is_default=False,
            usage_count=0
        )

        # Cardiology Consult Template
        cardiology_template = Template(
            specialty_name="Cardiology Consult",
            description="Specialized cardiovascular consultation format",
            prompt_template="""You are a cardiologist providing consultation. Format the documentation as follows:

Cardiac History: Summarize the patient's cardiovascular history including risk factors (hypertension, diabetes, hyperlipidemia, smoking, family history).

Current Cardiac Symptoms: Detailed description of chest pain, shortness of breath, palpitations, edema, or other cardiac symptoms.

Cardiac Diagnostic Testing: Review any EKGs, echocardiograms, stress tests, or cardiac catheterizations mentioned.

Cardiac Medications: Focus on cardiac medications including antiplatelet agents, anticoagulants, beta-blockers, ACE inhibitors, statins, etc.

Cardiovascular Assessment: Your clinical impression of the cardiac condition.

Recommendations: Specific cardiac management recommendations including medications, procedures, or lifestyle modifications.

Write in narrative format suitable for a cardiology consultation.""",
            is_default=False,
            usage_count=0
        )

        db.add_all([psychiatry_template, general_template, cardiology_template])
        db.commit()
        logger.info("Seed templates created successfully")

    # Check if provider configs exist
    existing_providers = db.query(ProviderConfig).count()
    if existing_providers == 0:
        logger.info("Creating default provider configurations...")

        anthropic_config = ProviderConfig(
            provider_name="anthropic",
            api_key=settings.ANTHROPIC_API_KEY if settings.ANTHROPIC_API_KEY else None,
            default_model=settings.ANTHROPIC_DEFAULT_MODEL,
            is_enabled=True,
            is_default=True
        )

        openai_config = ProviderConfig(
            provider_name="openai",
            api_key=settings.OPENAI_API_KEY if settings.OPENAI_API_KEY else None,
            default_model=settings.OPENAI_DEFAULT_MODEL,
            is_enabled=False,
            is_default=False
        )

        ollama_config = ProviderConfig(
            provider_name="ollama",
            api_base_url=settings.OLLAMA_BASE_URL,
            default_model=settings.OLLAMA_DEFAULT_MODEL,
            is_enabled=False,
            is_default=False
        )

        db.add_all([anthropic_config, openai_config, ollama_config])
        db.commit()
        logger.info("Default provider configurations created")
