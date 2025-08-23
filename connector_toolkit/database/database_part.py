
from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class DBPart:
    part_number: str
    text_ens: List[str]