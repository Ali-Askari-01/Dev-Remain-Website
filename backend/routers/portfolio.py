from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_db
from models.db_models import PortfolioCategory, PortfolioProject
from models.schemas import PortfolioDetail, PortfolioListItem

router = APIRouter(prefix="/v1", tags=["portfolio"])


def _to_list_item(project: PortfolioProject) -> PortfolioListItem:
    return PortfolioListItem(
        id=str(project.id),
        title=project.title,
        slug=project.slug,
        short_description=project.short_description,
        tech_stack=project.tech_stack or [],
        thumbnail_url=project.thumbnail_url,
        live_url=project.live_url,
        github_url=project.github_url,
        category=project.category.value,
        is_featured=project.is_featured,
        sort_order=project.sort_order,
        published_at=project.published_at,
    )


@router.get("/portfolio", response_model=list[PortfolioListItem])
def list_portfolio(
    category: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    stmt = (
        select(PortfolioProject)
        .where(PortfolioProject.published_at.isnot(None))
        .order_by(PortfolioProject.sort_order.asc(), PortfolioProject.published_at.desc())
    )

    if category:
        try:
            cat = PortfolioCategory(category)
            stmt = stmt.where(PortfolioProject.category == cat)
        except ValueError:
            raise HTTPException(status_code=422, detail="Invalid category")

    projects = db.scalars(stmt).all()
    return [_to_list_item(p) for p in projects]


@router.get("/portfolio/{slug}", response_model=PortfolioDetail)
def get_portfolio_detail(slug: str, db: Session = Depends(get_db)):
    project = db.scalar(
        select(PortfolioProject).where(
            PortfolioProject.slug == slug,
            PortfolioProject.published_at.isnot(None),
        )
    )
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    item = _to_list_item(project)
    return PortfolioDetail(**item.model_dump(), full_description=project.full_description)
