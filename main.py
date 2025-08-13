from collections import defaultdict
from datetime import datetime, timedelta
import json
import os
from pathlib import Path
import sys
from typing import Dict, List, Optional

import numpy as np
import pandas as pd
import requests


class DataProcessor:
    def __init__(self, data_path: str, output_path: str = None):
        self.data_path = data_path
        self.output_path = output_path if output_path else "output.json"
        self.processed_data = []

    def load_data(self):
        """Carrega dados do arquivo"""
        if not os.path.exists(self.data_path):
            raise FileNotFoundError(f"Arquivo {self.data_path} não encontrado")

        with open(self.data_path, "r") as f:
            return json.load(f)

    def process_item(self, item: Dict) -> Dict:
        """Processa um item individual"""
        processed = {
            "id": item.get("id"),
            "name": item.get("name", "").strip().title(),
            "value": float(item.get("value", 0)),
            "timestamp": datetime.now().isoformat(),
            "category": item.get("category", "unknown").lower(),
        }

        if processed["value"] > 100:
            processed["high_value"] = True
        else:
            processed["high_value"] = False

        return processed

    def filter_data(self, data: List[Dict], min_value: float = 0) -> List[Dict]:
        """Filtra dados baseado no valor mínimo"""
        return [item for item in data if item.get("value", 0) >= min_value]

    def group_by_category(self, data: List[Dict]) -> Dict:
        """Agrupa dados por categoria"""
        grouped = defaultdict(list)
        for item in data:
            grouped[item["category"]].append(item)
        return dict(grouped)

    def calculate_stats(self, data: List[Dict]) -> Dict:
        """Calcula estatísticas dos dados"""
        if not data:
            return {}

        values = [item["value"] for item in data]
        return {
            "count": len(values),
            "mean": np.mean(values),
            "median": np.median(values),
            "std": np.std(values),
            "min": min(values),
            "max": max(values),
        }

    def save_results(self, data: Dict):
        """Salva resultados em arquivo"""
        with open(self.output_path, "w") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Resultados salvos em {self.output_path}")

    def run_pipeline(self, min_value: float = 0):
        """Executa o pipeline completo"""
        print("Iniciando processamento...")

        # Carrega dados
        raw_data = self.load_data()
        print(f"Carregados {len(raw_data)} registros")

        # Processa itens
        processed_data = [self.process_item(item) for item in raw_data]

        # Filtra dados
        filtered_data = self.filter_data(processed_data, min_value)
        print(f"Filtrados {len(filtered_data)} registros")

        # Agrupa por categoria
        grouped_data = self.group_by_category(filtered_data)

        # Calcula estatísticas
        results = {}
        for category, items in grouped_data.items():
            results[category] = {"items": items, "stats": self.calculate_stats(items)}

        # Salva resultados
        self.save_results(results)

        return results


def main():
    """Função principal"""
    if len(sys.argv) < 2:
        print("Uso: python script.py <caminho_do_arquivo>")
        sys.exit(1)

    data_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None

    processor = DataProcessor(data_path, output_path)

    try:
        results = processor.run_pipeline(min_value=10)
        print("Processamento concluído com sucesso!")

        # Mostra resumo
        total_categories = len(results)
        total_items = sum(len(cat_data["items"]) for cat_data in results.values())
        print(f"Total de categorias: {total_categories}")
        print(f"Total de itens processados: {total_items}")

    except Exception as e:
        print(f"Erro durante o processamento: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
