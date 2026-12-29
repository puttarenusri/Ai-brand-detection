
import torch
import torch.nn.functional as F


def calculate_similarity(
    embedding1: torch.Tensor,
    embedding2: torch.Tensor
) -> float:

    if embedding1.shape != embedding2.shape:
        raise ValueError("Both embeddings must have the same dimensions.")

    embedding1 = F.normalize(
        embedding1.reshape(1, -1), p=2, dim=1
    )
    embedding2 = F.normalize(
        embedding2.reshape(1, -1), p=2, dim=1
    )

    similarity = F.cosine_similarity(embedding1, embedding2)

    return float(similarity.item())


def find_best_match(
    query_embedding: torch.Tensor,
    brand_embeddings: dict
) -> dict:

    if not brand_embeddings:
        raise ValueError("No brand reference embeddings provided.")

    results = {}

    for brand_name, references in brand_embeddings.items():

        # Support a single embedding or multiple reference images.
        if isinstance(references, torch.Tensor):
            reference_list = [references]
        else:
            reference_list = [
                item["embedding"] for item in references
            ]

        if not reference_list:
            continue

        scores = [
            calculate_similarity(query_embedding, reference)
            for reference in reference_list
        ]

        results[brand_name] = round(max(scores), 4)

    if not results:
        raise ValueError("No valid reference embeddings found.")

    best_brand = max(results, key=results.get)

    return {
        "matched_brand": best_brand,
        "similarity_score": results[best_brand],
        "all_scores": results
    }


if __name__ == "__main__":
    logo1 = torch.rand(2048)
    logo2 = torch.rand(2048)

    score = calculate_similarity(logo1, logo2)

    print("Cosine similarity test successful!")
    print("Similarity score:", round(score, 4))
