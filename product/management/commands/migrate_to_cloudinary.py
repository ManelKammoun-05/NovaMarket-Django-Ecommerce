from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand

from product.models import Product


class Command(BaseCommand):
    help = "Migrate existing images and thumbnails to Cloudinary"

    def handle(self, *args, **options):

        products = Product.objects.all()

        success = 0
        failed = 0
        skipped = 0

        self.stdout.write("")
        self.stdout.write(self.style.SUCCESS("=" * 60))
        self.stdout.write(self.style.SUCCESS(f"{products.count()} products found"))
        self.stdout.write(self.style.SUCCESS("=" * 60))

        for product in products:

            self.stdout.write("")
            self.stdout.write("-" * 60)
            self.stdout.write(f"Product : {product.name}")

            try:

                migrated = False

                # --------------------------
                # IMAGE
                # --------------------------

                if product.image:

                    image_path = Path(settings.MEDIA_ROOT) / product.image.name

                    if image_path.exists():

                        self.stdout.write("Uploading image...")

                        with image_path.open("rb") as f:

                            product.image.save(
                                image_path.name,
                                File(f),
                                save=False,
                            )

                        migrated = True

                        self.stdout.write(
                            self.style.SUCCESS("✓ Image migrated")
                        )

                    else:

                        self.stdout.write(
                            self.style.WARNING(
                                f"Image not found : {image_path}"
                            )
                        )

                # --------------------------
                # THUMBNAIL
                # --------------------------

                if product.thumbnail:

                    thumb_path = Path(settings.MEDIA_ROOT) / product.thumbnail.name

                    if not thumb_path.exists():

                        thumb_path = (
                            Path(settings.MEDIA_ROOT)
                            / "uploads"
                            / Path(product.thumbnail.name).name
                        )

                    if thumb_path.exists():

                        self.stdout.write("Uploading thumbnail...")

                        with thumb_path.open("rb") as f:

                            product.thumbnail.save(
                                thumb_path.name,
                                File(f),
                                save=False,
                            )

                        migrated = True

                        self.stdout.write(
                            self.style.SUCCESS("✓ Thumbnail migrated")
                        )

                    else:

                        self.stdout.write(
                            self.style.WARNING(
                                f"Thumbnail not found : {thumb_path}"
                            )
                        )

                if migrated:

                    product.save()

                    success += 1

                    self.stdout.write(
                        self.style.SUCCESS("✓ Product updated")
                    )

                else:

                    skipped += 1

                    self.stdout.write(
                        self.style.WARNING(
                            "Nothing to migrate"
                        )
                    )

            except Exception as e:

                failed += 1

                self.stdout.write(
                    self.style.ERROR(str(e))
                )

        self.stdout.write("")
        self.stdout.write(self.style.SUCCESS("=" * 60))
        self.stdout.write(self.style.SUCCESS("Migration finished"))
        self.stdout.write(self.style.SUCCESS("=" * 60))
        self.stdout.write(f"Successful : {success}")
        self.stdout.write(f"Skipped    : {skipped}")
        self.stdout.write(f"Errors     : {failed}")
        self.stdout.write(self.style.SUCCESS("=" * 60))