from typing import Generic, TypeVar, List, Optional
from pydantic import BaseModel

T = TypeVar("T")

class ErrorRest(BaseModel):
    codigo: int
    mensaje: str
    campo: Optional[str] = None

class ResponseRest(BaseModel, Generic[T]):
    data: Optional[T] = None
    errors: List[ErrorRest] = []