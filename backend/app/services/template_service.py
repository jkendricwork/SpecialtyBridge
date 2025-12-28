from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.models.template import Template
from app.schemas.template import TemplateCreate, TemplateUpdate
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)


class TemplateService:
    """Service for template management operations"""

    @staticmethod
    def get_all_templates(
        db: Session,
        sort_by: str = "specialty_name",
        order: str = "asc",
        search: Optional[str] = None
    ) -> List[Template]:
        """Get all templates with optional filtering and sorting"""
        query = db.query(Template)

        # Apply search filter
        if search:
            query = query.filter(Template.specialty_name.ilike(f"%{search}%"))

        # Apply sorting
        if sort_by == "created_at":
            sort_column = Template.created_at
        elif sort_by == "usage_count":
            sort_column = Template.usage_count
        else:
            sort_column = Template.specialty_name

        if order == "desc":
            query = query.order_by(sort_column.desc())
        else:
            query = query.order_by(sort_column.asc())

        return query.all()

    @staticmethod
    def get_template_by_id(db: Session, template_id: str) -> Optional[Template]:
        """Get a specific template by ID"""
        return db.query(Template).filter(Template.id == template_id).first()

    @staticmethod
    def create_template(db: Session, template: TemplateCreate) -> Template:
        """Create a new template"""
        try:
            # If this template is marked as default, unset other defaults
            if template.is_default:
                db.query(Template).update({Template.is_default: False})

            db_template = Template(**template.model_dump())
            db.add(db_template)
            db.commit()
            db.refresh(db_template)

            logger.info(f"Created template: {db_template.specialty_name}")
            return db_template

        except IntegrityError as e:
            db.rollback()
            logger.error(f"Failed to create template: {str(e)}")
            raise ValueError(f"Template with specialty name '{template.specialty_name}' already exists")

    @staticmethod
    def update_template(
        db: Session,
        template_id: str,
        template: TemplateUpdate
    ) -> Optional[Template]:
        """Update an existing template"""
        db_template = TemplateService.get_template_by_id(db, template_id)
        if not db_template:
            return None

        try:
            update_data = template.model_dump(exclude_unset=True)

            # If setting this template as default, unset other defaults
            if update_data.get("is_default"):
                db.query(Template).filter(Template.id != template_id).update(
                    {Template.is_default: False}
                )

            # Apply updates
            for field, value in update_data.items():
                setattr(db_template, field, value)

            db.commit()
            db.refresh(db_template)

            logger.info(f"Updated template: {db_template.specialty_name}")
            return db_template

        except IntegrityError as e:
            db.rollback()
            logger.error(f"Failed to update template: {str(e)}")
            raise ValueError(f"Template with specialty name '{template.specialty_name}' already exists")

    @staticmethod
    def delete_template(db: Session, template_id: str) -> bool:
        """Delete a template"""
        db_template = TemplateService.get_template_by_id(db, template_id)
        if not db_template:
            return False

        try:
            db.delete(db_template)
            db.commit()
            logger.info(f"Deleted template: {db_template.specialty_name}")
            return True
        except Exception as e:
            db.rollback()
            logger.error(f"Failed to delete template: {str(e)}")
            raise

    @staticmethod
    def duplicate_template(db: Session, template_id: str) -> Optional[Template]:
        """Duplicate an existing template"""
        original = TemplateService.get_template_by_id(db, template_id)
        if not original:
            return None

        # Create new template with (Copy) suffix
        new_template = Template(
            specialty_name=f"{original.specialty_name} (Copy)",
            description=original.description,
            prompt_template=original.prompt_template,
            is_default=False,
            usage_count=0
        )

        db.add(new_template)
        db.commit()
        db.refresh(new_template)

        logger.info(f"Duplicated template: {original.specialty_name}")
        return new_template

    @staticmethod
    def increment_usage(db: Session, template_id: str):
        """Increment the usage counter for a template"""
        db_template = TemplateService.get_template_by_id(db, template_id)
        if db_template:
            db_template.usage_count += 1
            db.commit()

    @staticmethod
    def get_default_template(db: Session) -> Optional[Template]:
        """Get the default template"""
        return db.query(Template).filter(Template.is_default == True).first()
