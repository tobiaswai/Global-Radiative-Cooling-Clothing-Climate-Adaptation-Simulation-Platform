"""Shared assumption-variant override model for robustness studies and min-max robust optimization (Stage 17/33, ADR 0017/0033)."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field, ValidationError

from app.schemas.environment import EnvironmentAssumptions
from app.schemas.simulation import PersonInput

VARIANT_KEY_PATTERN = r"^[a-z0-9]+(?:[-_][a-z0-9]+)*$"
RESERVED_KEYS = frozenset({"baseline"})


class AssumptionVariant(BaseModel):
    key: str = Field(min_length=1, max_length=40, pattern=VARIANT_KEY_PATTERN)
    label: str = Field(min_length=1, max_length=120)
    environment_overrides: dict[str, Any] = Field(default_factory=dict)
    person_overrides: dict[str, Any] = Field(default_factory=dict)

    @property
    def is_reference(self) -> bool:
        return not self.environment_overrides and not self.person_overrides


def resolve_variant_context(
    base_environment: EnvironmentAssumptions,
    base_person: PersonInput,
    variant: AssumptionVariant,
) -> tuple[EnvironmentAssumptions, PersonInput]:
    """Return validated (EnvironmentAssumptions, PersonInput) with variant overrides applied."""
    unknown_person = sorted(set(variant.person_overrides) - set(PersonInput.model_fields))
    if unknown_person:
        raise ValueError(f"variant {variant.key}: unknown person fields {unknown_person}")
    try:
        environment = EnvironmentAssumptions(
            **{**base_environment.model_dump(), **variant.environment_overrides}
        )
        person = PersonInput(**{**base_person.model_dump(), **variant.person_overrides})
        return environment, person
    except ValidationError as error:
        first = error.errors()[0]
        location = ".".join(str(part) for part in first["loc"])
        raise ValueError(f"variant {variant.key}: {location}: {first['msg']}") from error
