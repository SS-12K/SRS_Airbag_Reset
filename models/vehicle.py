from dataclasses import dataclass


@dataclass
class VehicleProfile:
    """Descriptor for a BMW vehicle the assistant can interact with."""

    brand: str
    model: str
    year: int
    vin: str

    @property
    def identifier(self) -> str:
        return f"{self.brand}-{self.model}-{self.year}-{self.vin[-6:]}"

    def __str__(self) -> str:
        return f"{self.brand} {self.model} ({self.year})"

