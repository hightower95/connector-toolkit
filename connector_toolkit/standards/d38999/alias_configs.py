from __future__ import annotations
from typing import TYPE_CHECKING, Optional
if TYPE_CHECKING:
    from connector_toolkit.standards.d38999.connector import D38999Connector

from connector_toolkit.standards.config import AliasConfig
import re
# First side is the family code, second side is TVS code
tvs_mapping = {
    "shell_type": {
        "20": "P00",
        "24": "07",
        "26": "06",

    },
    "material": {
        "W": "RW",
        "ZN": "ZN",
        "F": "RF"
    },
    "shell_size": {
        "A": "9",
        "B": "11",
        "C": "13",
        "D": "15",
        "E": "17",
        "F": "19",
        "G": "21",
        "H": "23",
        "J": "25",
    },
}

def _reversed(mapping: dict) -> dict:
    inverted = {}
    for key, subdict in mapping.items():
        inverted[key] = {v: k for k, v in subdict.items()}
    return inverted

class AmphenolTVS(AliasConfig):
    name = "Amphenol-TVS"
    part_family = "TVS"

    @staticmethod
    def generate_alias_from_connector(connector: D38999Connector) -> str:
        from connector_toolkit.standards.d38999.mapper import D38999Mapper


        style = tvs_mapping["shell_type"].get(connector.shell_type.code, "??")
        shell_class = tvs_mapping["material"].get(connector.material.code, "??")
        shell_size = tvs_mapping["shell_size"].get(connector.shell_size.code, "??")
        contact_arrangement = connector.contact_arrangement.code
        contact_style = connector.contact_type.code
        keying = connector.keying.code
        return f"TV{style}{shell_class}-{shell_size}-{contact_arrangement}{contact_style}{keying}"

    @staticmethod
    def generate_connector_from_alias(alias: str) -> D38999Connector | None:
        from connector_toolkit.standards.d38999.connector import D38999Connector
        if not alias.startswith("TV"):
            return None
        # Example: TVP00RW350NA
        # also:    TVS06ZN-11-15
        # pattern = r"^(TVS?|TV)(P00|06|07)[A-Za-z]{1,2}-(\d+)-(\d+)(P|S)([A-Za-z])\(([^)]+)\)$"
        pattern = r"^(TVS|TV)(P00|06|07)([A-Za-z]{1,2})-(\d+)-(\d+)(P|S)([A-Za-z])(\s?\((.+)\))?$"
        match = re.match(pattern, alias)
        if not match:
            return None

        d38999_mapping = _reversed(tvs_mapping) # for converting TVS codes to D38999 codes

        style = match.group(2)
        material = match.group(3)
        shell_size = match.group(4)
        contact_arrangement = match.group(5)
        contact_style = match.group(6)
        keying = match.group(7)

        style = d38999_mapping["shell_type"].get(style, "P00")
        material = d38999_mapping["material"].get(material, "RW")
        shell_size = d38999_mapping["shell_size"].get(shell_size, "??")
        # contact_arrangement = d38999_mapping["contact_arrangement"].get(contact_arrangement, "??")
        # contact_style = d38999_mapping["contact_style"].get(contact_style, "??")
        # keying = d38999_mapping["keying"].get(keying, "??")

        return D38999Connector.from_aspect_codes(
            shell_type=style,
            material=material,
            shell_size=shell_size,
            contact_arrangement=contact_arrangement,
            contact_type=contact_style,
            keying=keying
        )


D38999_ALIASES = [AmphenolTVS]