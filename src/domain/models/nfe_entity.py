from typing import Optional

from pydantic import BaseModel, Field


class NFeEntity(BaseModel):
    chave_acesso: Optional[str] = Field(None, description="Chave de acesso da nota fiscal eletrônica (44 dígitos)")
