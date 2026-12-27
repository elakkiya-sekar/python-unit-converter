from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class UnitSpec:
    category: str
    to_base: Callable[[float], float]
    from_base: Callable[[float], float]


def _linear(factor: float) -> tuple[Callable[[float], float], Callable[[float], float]]:
    return (lambda x: x * factor, lambda x: x / factor)


UNITS: dict[str, UnitSpec] = {
    # Length (base: meter)
    "m": UnitSpec("length", *_linear(1.0)),
    "km": UnitSpec("length", *_linear(1_000.0)),
    "cm": UnitSpec("length", *_linear(0.01)),
    "mm": UnitSpec("length", *_linear(0.001)),
    "mi": UnitSpec("length", *_linear(1_609.344)),
    "ft": UnitSpec("length", *_linear(0.3048)),
    "in": UnitSpec("length", *_linear(0.0254)),
    # Mass (base: kilogram)
    "kg": UnitSpec("mass", *_linear(1.0)),
    "g": UnitSpec("mass", *_linear(0.001)),
    "mg": UnitSpec("mass", *_linear(1e-6)),
    "lb": UnitSpec("mass", *_linear(0.45359237)),
    "oz": UnitSpec("mass", *_linear(0.028349523125)),
    # Temperature (base: kelvin)
    "K": UnitSpec("temperature", lambda c: c, lambda k: k),
    "C": UnitSpec("temperature", lambda c: c + 273.15, lambda k: k - 273.15),
    "F": UnitSpec(
        "temperature",
        lambda f: (f - 32.0) * 5.0 / 9.0 + 273.15,
        lambda k: (k - 273.15) * 9.0 / 5.0 + 32.0,
    ),
}


def normalize_unit(unit: str) -> str:
    cleaned = unit.strip()
    if cleaned in UNITS:
        return cleaned
    lowered = cleaned.lower()
    aliases = {"c": "C", "f": "F", "k": "K", "lbs": "lb", "meter": "m", "meters": "m"}
    if lowered in aliases:
        return aliases[lowered]
    if lowered in UNITS:
        return lowered
    raise ValueError(f"Unknown unit: {unit!r}")


def convert(value: float, from_unit: str, to_unit: str) -> float:
    src = UNITS[normalize_unit(from_unit)]
    dst = UNITS[normalize_unit(to_unit)]

    if src.category != dst.category:
        raise ValueError(
            f"Incompatible categories: cannot convert {src.category} to {dst.category}"
        )

    if src.category == "temperature":
        if normalize_unit(from_unit) == "K" and value < 0:
            raise ValueError("Kelvin cannot be negative.")
        if normalize_unit(to_unit) == "C" and src.to_base(value) < 0:
            raise ValueError("Temperature is below absolute zero.")

    base_value = src.to_base(value)
    return dst.from_base(base_value)