
from pathlib import Path
from markitdown import MarkItDown
import logging

# ==================================
# 1. Configuration
# ==================================

INPUT_FOLDER = Path("documents")
OUTPUT_FOLDER = Path("converted")
LOG_FOLDER = Path("logs")
LOG_FILE = LOG_FOLDER / "conversion.log"

md = MarkItDown()

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
LOG_FOLDER.mkdir(parents=True, exist_ok=True)

# ==================================
# 2. Configure Logging
# ==================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# ==================================
# 3. Find PDF files recursively
# ==================================

pdf_files = sorted(INPUT_FOLDER.rglob("*.pdf"))

total = len(pdf_files)
success = 0
failed = 0
skipped = 0

logger.info("=" * 45)
logger.info("PDF to Markdown Converter started")
logger.info(f"PDF files found: {total}")

# ==================================
# 4. Convert PDF files
# ==================================

for pdf_file in pdf_files:

    relative_path = pdf_file.relative_to(INPUT_FOLDER)
    output_file = (OUTPUT_FOLDER / relative_path).with_suffix(".md")

    output_file.parent.mkdir(parents=True, exist_ok=True)

    if output_file.exists():
        logger.warning(f"SKIPPED: {relative_path}")
        skipped += 1
        continue

    try:
        logger.info(f"CONVERTING: {relative_path}")

        result = md.convert(str(pdf_file))

        output_file.write_text(
            result.text_content,
            encoding="utf-8"
        )

        logger.info(f"SUCCESS: {output_file}")
        success += 1

    except Exception:
        logger.exception(f"FAILED: {relative_path}")
        failed += 1

# ==================================
# 5. Conversion Summary
# ==================================

logger.info("=" * 45)
logger.info("CONVERSION SUMMARY")
logger.info(f"Total PDF files: {total}")
logger.info(f"Successful: {success}")
logger.info(f"Failed: {failed}")
logger.info(f"Skipped: {skipped}")
logger.info("Conversion process completed.")
logger.info("=" * 45)
