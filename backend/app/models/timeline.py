from typing import Literal, Union

from pydantic import BaseModel, Field, RootModel


class DialogueBlock(BaseModel):
    type: Literal["dialogue"] = "dialogue"
    personnage: str
    texte: str
    emotion: str = "neutre"
    vitesse: float = Field(default=1.0, ge=0.5, le=2.0)


class BruitageBlock(BaseModel):
    type: Literal["bruitage"] = "bruitage"
    effet: str
    volume: float = Field(default=1.0, ge=0.0, le=1.0)


class MusiqueBlock(BaseModel):
    type: Literal["musique"] = "musique"
    ambiance: str
    volume: float = Field(default=0.4, ge=0.0, le=1.0)


TimelineBlock = Union[DialogueBlock, BruitageBlock, MusiqueBlock]


class Timeline(RootModel[list[TimelineBlock]]):
    """Ordered production script consumed by the mixer."""
