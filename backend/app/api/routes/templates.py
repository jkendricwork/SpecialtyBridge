from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.template import TemplateCreate, TemplateUpdate, TemplateResponse
from app.services.template_service import TemplateService
from typing import List, Optional
import logging

router = APIRouter(prefix="/api/v1/templates", tags=["templates"])
logger = logging.getLogger(__name__)


@router.get("", response_model=List[TemplateResponse])
def list_templates(
    sort_by: str = Query("specialty_name", regex="^(specialty_name|created_at|usage_count)$"),
    order: str = Query("asc", regex="^(asc|desc)$"),
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get all templates with optional filtering and sorting"""
    templates = TemplateService.get_all_templates(db, sort_by=sort_by, order=order, search=search)
    return templates


@router.get("/{template_id}", response_model=TemplateResponse)
def get_template(template_id: str, db: Session = Depends(get_db)):
    """Get a specific template by ID"""
    template = TemplateService.get_template_by_id(db, template_id)
    if not template:
        raise HTTPException(status_code=404, detail="Template not found")
    return template


@router.post("", response_model=TemplateResponse, status_code=201)
def create_template(template: TemplateCreate, db: Session = Depends(get_db)):
    """Create a new template"""
    try:
        return TemplateService.create_template(db, template)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.put("/{template_id}", response_model=TemplateResponse)
def update_template(
    template_id: str,
    template: TemplateUpdate,
    db: Session = Depends(get_db)
):
    """Update an existing template"""
    try:
        updated_template = TemplateService.update_template(db, template_id, template)
        if not updated_template:
            raise HTTPException(status_code=404, detail="Template not found")
        return updated_template
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.delete("/{template_id}", status_code=204)
def delete_template(template_id: str, db: Session = Depends(get_db)):
    """Delete a template"""
    success = TemplateService.delete_template(db, template_id)
    if not success:
        raise HTTPException(status_code=404, detail="Template not found")
    return None


@router.post("/{template_id}/duplicate", response_model=TemplateResponse, status_code=201)
def duplicate_template(template_id: str, db: Session = Depends(get_db)):
    """Duplicate an existing template"""
    duplicated = TemplateService.duplicate_template(db, template_id)
    if not duplicated:
        raise HTTPException(status_code=404, detail="Template not found")
    return duplicated
