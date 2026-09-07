import inspect

from enum import Enum
from dataclasses import dataclass
from typing import Callable, Any, Dict

# ============================================================
# 1. NetworkType Enum – Namen der unterstützten Netzwerktypen
# ============================================================
class NetworkType(Enum):
    BKAL = "BkAl"
    BKAP = "BkAp"
    BKAP_OHDB = "BkApOhDB"
    BKBP = "BkBp"
    BKSB = "BkSb"
    BKSB_OHRMV = "BkSbOhRMV"
    BKSB_OERT = "BkSbOert"
    BKSB_OERT_OHBM = "BkSbOertOhBM"
    BKSB_KL = "BkSbKl"
    BKSB_KL_OHBM ="BkSbKlOhBM"
    BKSB_KL_OhOe = "BkSbKlOhOe"
    BKSGST = "BkSgSt"
    BKSGST_OHG = "BkSgStOhG"
    BKSGST_OERT = "BkSgStOert"
    BKZL = "BkZl"
    BkSw = "BkSw"
    BkBa = "BkBa"


# ============================================================
# 2. Dataclass für saubere Konfiguration
# ============================================================
@dataclass(frozen=True)
class NetworkConfig:
    function: Callable


# ============================================================
# 3. Registry‑Klasse – zentrale Ablage und Aufruf der Funktionen
# ============================================================
class NetworkRegistry:
    def __init__(self):
        # Mapping von NetworkType → NetworkConfig
        self._registry: Dict[NetworkType, NetworkConfig] = {}

    def register(self, network_type: NetworkType, function: Callable) -> None:
        """Registriert eine Erzeugungsfunktion für `network_type`."""
        if network_type in self._registry:
            raise ValueError(f"{network_type.value} ist bereits registriert.")
        self._registry[network_type] = NetworkConfig(function)

    def get_config(self, network_type: NetworkType) -> NetworkConfig:
        """Gibt die Konfiguration für einen Typ zurück oder wirft Fehler."""
        config = self._registry.get(network_type)
        if not config:
            raise ValueError(f"Unbekannter Netzwerktyp: {network_type.value}")
        return config

    def execute(self, network_type: NetworkType, **kwargs) -> Any:
        """
        Führt die registrierte Funktion aus.
        Es werden nur die Keywords übergeben, die die Funktion auch erwartet.
        """
        config = self.get_config(network_type)

        sig = inspect.signature(config.function)
        allowed_keys = sig.parameters.keys()

        filtered_kwargs = {k: v for k, v in kwargs.items() if k in allowed_keys}

        return config.function(**filtered_kwargs)


# ============================================================
# Registry initialisieren mit den vorliegenden Modulen
# ============================================================
def create_default_registry() -> NetworkRegistry:
    from BkAl import create_BkAl_Network
    from BkBp import create_BkBp_Network
    from BkZl import create_BkZl_Network
    from BkAp import create_BkAp_Network
    from BkApOhDB import create_BkAp_OhDB_Network
    from BkSb import create_BkSb_Network
    from BkSbOhRMV import create_BkSbOhRMV_Network
    from BkSbKl import create_BkSbKl_Network
    from BkSbKlOhBM import create_BkSbKlOhBM_Network
    from BkSbKlOhOe import create_BkSbKlOhOe_Network
    from BkSgSt import create_BkSgSt_Network
    from BkSgStOhG import create_BkSgSt_OhG_Network
    from BkSgStOertlich import create_BkSgSt_Oertlich_Network
    from BkSbOertlich import create_BkSb_Oertlich_Network
    from BkSbOertlichOhBM import create_BkSb_Oertlich_OhBM_Network

    registry = NetworkRegistry()

    registry.register(NetworkType.BKAL, create_BkAl_Network)
    registry.register(NetworkType.BKAP, create_BkAp_Network)
    registry.register(NetworkType.BKAP_OHDB, create_BkAp_OhDB_Network)
    registry.register(NetworkType.BKBP, create_BkBp_Network)
    registry.register(NetworkType.BKSB, create_BkSb_Network)
    registry.register(NetworkType.BKSB_OHRMV, create_BkSbOhRMV_Network)
    registry.register(NetworkType.BKSB_OERT, create_BkSb_Oertlich_Network)
    registry.register(NetworkType.BKSB_OERT_OHBM, create_BkSb_Oertlich_OhBM_Network)
    registry.register(NetworkType.BKSB_KL, create_BkSbKl_Network)
    registry.register(NetworkType.BKSB_KL_OHBM, create_BkSbKlOhBM_Network)
    registry.register(NetworkType.BKSB_KL_OhOe, create_BkSbKlOhOe_Network)
    registry.register(NetworkType.BKSGST, create_BkSgSt_Network)
    registry.register(NetworkType.BKSGST_OHG, create_BkSgSt_OhG_Network)
    registry.register(NetworkType.BKSGST_OERT, create_BkSgSt_Oertlich_Network)
    registry.register(NetworkType.BKZL, create_BkZl_Network)

    return registry


# ============================================================
# 5. Beispiel‑Verwendung
# ============================================================
if __name__ == "__main__":
    import xml.etree.ElementTree as ET

    root = ET.Element("networks")
    registry = create_default_registry()

    registry.execute(
        NetworkType.BKAL,
        klarterxtganz="Text",
        datenpunkt="DP1",
        networks=root,
        typ_flag="hi",
        papa=34564
    )

    print(ET.tostring(root, encoding="unicode"))