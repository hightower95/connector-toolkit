
from dataclasses import dataclass
from typing import Optional, List

@dataclass(frozen=True, kw_only=True)
class AspectValue:
    name: str
    alternative_names: list[str]
    short_name: str

@dataclass(frozen=True)
class ConnectorPartAspect:
    name: str
    values: list[AspectValue]
    default_value: Optional[AspectValue] = None

    def get_relevant_text_en(self, text_ens: list[str]) -> Optional[str]:

        for text_en in text_ens:
            # Check if the aspect name is in the text_en
            
            for value in self.values:
                if value.name in text_en:
                    return text_en
                for alt_name in value.alternative_names:
                    if alt_name in text_en:
                        return text_en
                    
        return None


# Example of a ConnectorPartAspect for materials
# Materials = ConnectorPartAspect(
#     name="Materials",
#     values=[
#         AspectValue(name="Cadmium Plated", alternative_names=["Cadmium"], short_name="W")
#     ]
# )