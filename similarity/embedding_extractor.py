
from pathlib import Path

import torch
import torch.nn.functional as F
from PIL import Image
from torchvision.models import resnet50, ResNet50_Weights


DEVICE = torch.device("cpu")


class ResNet50FeatureExtractor:
    """Extract 2048-dimensional features from logo images."""

    def __init__(self):
        weights = ResNet50_Weights.DEFAULT

        self.model = resnet50(weights=weights)

        # Remove the final classification layer.
        self.model = torch.nn.Sequential(
            *list(self.model.children())[:-1]
        )

        self.model.to(DEVICE)
        self.model.eval()

        self.preprocess = weights.transforms()

    def extract_embedding(self, image_path: str) -> torch.Tensor:
        path = Path(image_path)

        if not path.is_file():
            raise FileNotFoundError(f"Image not found: {path}")

        with Image.open(path) as image:
            image = image.convert("RGB")
            image_tensor = self.preprocess(image).unsqueeze(0)

        with torch.inference_mode():
            features = self.model(image_tensor.to(DEVICE))
            features = torch.flatten(features, start_dim=1)

            embedding = F.normalize(features, p=2, dim=1)

        return embedding.squeeze(0)


if __name__ == "__main__":
    extractor = ResNet50FeatureExtractor()

    print("ResNet50 feature extractor loaded successfully!")
    print("Device:", DEVICE)
    print("Feature vector dimensions: 2048")
