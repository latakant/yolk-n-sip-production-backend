from datetime import datetime
from enum import Enum
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ProductCategory(str, Enum):
    VEG = "VEG"
    NON_VEG = "NON_VEG"
    DRINKS = "DRINKS"


class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    description: str | None = Field(default=None, max_length=500)
    category: ProductCategory
    price_paise: int = Field(gt=0)


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=120)
    description: str | None = Field(default=None, max_length=500)
    category: ProductCategory | None = None
    price_paise: int | None = Field(default=None, gt=0)


class ProductRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    description: str | None
    category: ProductCategory
    price_paise: int
    is_active: bool
    is_available: bool
    created_at: datetime
    updated_at: datetime
