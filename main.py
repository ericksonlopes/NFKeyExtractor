import os
from pathlib import Path

from src.application.services.nfe_extractor_service import NFExtractor
from src.domain.models.nfe_entity import NFeEntity

if __name__ == "__main__":
    pwd = os.getcwd()

    for nfe in os.listdir("data"):
        path_nfe = Path(os.path.join(pwd, "data", nfe))
        nfe_bytes = path_nfe.read_bytes()
        nfe_extractor = NFExtractor(nfe_bytes)

        nfe_entity: NFeEntity = nfe_extractor.parse()

        print(f"Arquivo: {nfe} - Chave de Acesso: {nfe_entity.chave_acesso}")
