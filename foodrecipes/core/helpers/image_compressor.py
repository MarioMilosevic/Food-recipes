from io import BytesIO
from pathlib import Path

from PIL import Image
from django.core.files.base import ContentFile


class ImageCompressor:
    def __init__(self, max_size=(1920, 1080), quality=80):
        self.max_size = max_size
        self.quality = quality

    def compress(self, image_field):
        img = Image.open(image_field)

        if img.mode in ('RGBA', 'P'):
            img = img.convert('RGB')

        img.thumbnail(self.max_size, Image.Resampling.LANCZOS)  # samo smanjuje

        buffer = BytesIO()
        img.save(buffer, format="WEBP", quality=self.quality)
        return ContentFile(buffer.getvalue())

    def compress_field(self, field_file):
        # preskoči ako nema slike ili je već sačuvana
        if not field_file or field_file._committed:
            return

        name = f"{Path(field_file.name).stem}.webp"
        field_file.save(name, self.compress(field_file), save=False)


