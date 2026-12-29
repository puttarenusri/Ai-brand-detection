
from pathlib import Path

import torch

try:
    from .embedding_extractor import ResNet50FeatureExtractor
except ImportError:
    from embedding_extractor import ResNet50FeatureExtractor


SUPPORTED_FORMATS = {".jpg", ".jpeg", ".png", ".webp"}


class BrandReferenceDatabase:
    """Build a database of genuine brand logo embeddings."""

    def __init__(self, dataset_path: str):
        self.dataset_path = Path(dataset_path)
        self.extractor = ResNet50FeatureExtractor()
        self.brand_embeddings = {}

    def build_database(self):
        if not self.dataset_path.is_dir():
            raise FileNotFoundError(
                f"Dataset folder not found: {self.dataset_path}"
            )

        for brand_folder in sorted(self.dataset_path.iterdir()):
            if not brand_folder.is_dir():
                continue

            brand_name = brand_folder.name
            self.brand_embeddings[brand_name] = []

            for image_path in sorted(brand_folder.iterdir()):
                if image_path.suffix.lower() not in SUPPORTED_FORMATS:
                    continue

                try:
                    embedding = self.extractor.extract_embedding(
                        str(image_path)
                    )

                    self.brand_embeddings[brand_name].append({
                        "image_name": image_path.name,
                        "embedding": embedding
                    })

                    print(f"Processed: {brand_name}/{image_path.name}")

                except Exception as error:
                    print(f"Could not process {image_path}: {error}")

            if not self.brand_embeddings[brand_name]:
                del self.brand_embeddings[brand_name]

        print("\nReference database built successfully!")
        return self.brand_embeddings

    def get_brand_names(self):
        return list(self.brand_embeddings.keys())


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parents[1]
    dataset_path = project_root / "dataset" / "brand_references"

    database = BrandReferenceDatabase(str(dataset_path))
    database.build_database()

    print("Available brands:", database.get_brand_names())
