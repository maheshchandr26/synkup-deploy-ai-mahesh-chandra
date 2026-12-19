
import hashlib
import json
from pathlib import Path

from src.extract import extract_notice


def calculate_sha256(file_path):
    """Return the SHA-256 fingerprint of a file's contents."""
    digest = hashlib.sha256()

    with Path(file_path).open("rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            digest.update(chunk)

    return digest.hexdigest()


def save_manifest(manifest_path, manifest):
    """Save the processing manifest."""
    manifest_path = Path(manifest_path)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)

    temporary_path = manifest_path.with_suffix(".tmp")

    temporary_path.write_text(
        json.dumps(manifest, indent=4),
        encoding="utf-8",
    )

    temporary_path.replace(manifest_path)


def run_batch(
    input_dir="01-inputs",
    output_dir="outputs/batch",
    manifest_path="outputs/batch_manifest.json",
    extractor=None,
):
    """
    Process each unique PDF once.

    Files with an already processed SHA-256 hash are skipped.
    """
    if extractor is None:
        extractor = extract_notice

    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    manifest_path = Path(manifest_path)

    output_dir.mkdir(parents=True, exist_ok=True)

    if manifest_path.exists():
        manifest = json.loads(
            manifest_path.read_text(encoding="utf-8")
        )
    else:
        manifest = {"processed": {}}

    processed = 0
    skipped = 0
    unique_hashes = set()
    total_job_roles = 0

    pdf_files = sorted(input_dir.glob("*.pdf"))

    for pdf_path in pdf_files:
        file_hash = calculate_sha256(pdf_path)

        # Identical file content should not be processed twice.
        if file_hash in unique_hashes:
            skipped += 1
            continue

        unique_hashes.add(file_hash)

        previous = manifest["processed"].get(file_hash)

        # Skip content that already has a saved output.
        if previous:
            previous_output = Path(previous["output_file"])

            if previous_output.exists():
                skipped += 1
                total_job_roles += previous["job_role_count"]
                continue

        print(f"Processing: {pdf_path.name}")

        result = extractor(pdf_path)

        output_path = (
            output_dir / f"{pdf_path.stem}-{file_hash[:12]}.json"
        )

        output_path.write_text(
            json.dumps(result, indent=4, ensure_ascii=False),
            encoding="utf-8",
        )

        job_role_count = len(result.get("job_roles", []))

        manifest["processed"][file_hash] = {
            "source_name": pdf_path.name,
            "output_file": str(output_path),
            "job_role_count": job_role_count,
        }

        # Save after each successful extraction.
        save_manifest(manifest_path, manifest)

        processed += 1
        total_job_roles += job_role_count

    return {
        "input_file_count": len(pdf_files),
        "document_count": len(unique_hashes),
        "processed_count": processed,
        "skipped_count": skipped,
        "job_role_count": total_job_roles,
    }
