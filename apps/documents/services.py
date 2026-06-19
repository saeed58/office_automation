import hashlib
import mimetypes

from django.core.exceptions import ValidationError
from django.db import transaction

from apps.audit.models import LetterActionLog, LetterActionType
from apps.documents.models import (
    LetterDocument,
    LetterDocumentType,
    LetterDocumentVersion,
)
from apps.documents.validators import validate_document_file



class LetterDocumentService:
    @staticmethod
    def _ensure_actor(actor_user, actor_position):
        if actor_user is None:
            raise ValidationError("Actor user is required.")

        if actor_position is None:
            raise ValidationError("Actor position is required.")

    @staticmethod
    def _calculate_sha256(file) -> str:
        sha256 = hashlib.sha256()
        current_position = file.tell()

        for chunk in file.chunks():
            sha256.update(chunk)

        file.seek(current_position)

        return sha256.hexdigest()

    @staticmethod
    def _guess_mime_type(filename: str) -> str:
        mime_type, _ = mimetypes.guess_type(filename)
        return mime_type or ""

    @classmethod
    @transaction.atomic
    def upload_document(
        cls,
        *,
        letter,
        file,
        title: str,
        actor_user,
        actor_position,
        document_type: str = LetterDocumentType.ATTACHMENT,
        description: str = "",
    ) -> LetterDocument:
        cls._ensure_actor(actor_user, actor_position)

        if letter is None:
            raise ValidationError("Letter is required.")

        if file is None:
            raise ValidationError("File is required.")

        validate_document_file(file)

        document = LetterDocument.objects.create(
            letter=letter,
            title=title,
            document_type=document_type,
            description=description,
            uploaded_by_user=actor_user,
            uploaded_by_position=actor_position,
        )

        checksum = cls._calculate_sha256(file)

        version = LetterDocumentVersion.objects.create(
            document=document,
            version_number=1,
            file=file,
            original_filename=file.name,
            file_size=file.size,
            mime_type=cls._guess_mime_type(file.name),
            checksum_sha256=checksum,
            uploaded_by_user=actor_user,
            uploaded_by_position=actor_position,
            is_current=True,
        )

        LetterActionLog.objects.create(
            letter=letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=LetterActionType.DOCUMENT_UPLOADED,
            description="سند جدید برای نامه بارگذاری شد.",
            metadata={
                "document_id": str(document.id),
                "version_id": str(version.id),
                "document_title": document.title,
                "document_type": document.document_type,
                "version_number": 1,
                "original_filename": file.name,
                "file_size": file.size,
                "checksum_sha256": checksum,
            },
        )

        return document

    @classmethod
    @transaction.atomic
    def upload_new_version(
        cls,
        *,
        document,
        file,
        actor_user,
        actor_position,
    ) -> LetterDocumentVersion:
        cls._ensure_actor(actor_user, actor_position)

        if document is None:
            raise ValidationError("Document is required.")

        if file is None:
            raise ValidationError("File is required.")

        validate_document_file(file)

        document = LetterDocument.objects.select_for_update().get(id=document.id)

        latest_version = (
            LetterDocumentVersion.objects
            .filter(document=document)
            .select_for_update()
            .order_by("-version_number")
            .first()
        )

        next_version_number = 1
        if latest_version:
            next_version_number = latest_version.version_number + 1

        LetterDocumentVersion.objects.filter(document=document).update(
            is_current=False
        )

        checksum = cls._calculate_sha256(file)

        version = LetterDocumentVersion.objects.create(
            document=document,
            version_number=next_version_number,
            file=file,
            original_filename=file.name,
            file_size=file.size,
            mime_type=cls._guess_mime_type(file.name),
            checksum_sha256=checksum,
            uploaded_by_user=actor_user,
            uploaded_by_position=actor_position,
            is_current=True,
        )

        LetterActionLog.objects.create(
            letter=document.letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=LetterActionType.DOCUMENT_VERSION_UPLOADED,
            description="نسخه جدید سند نامه بارگذاری شد.",
            metadata={
                "document_id": str(document.id),
                "version_id": str(version.id),
                "version_number": version.version_number,
                "original_filename": file.name,
                "file_size": file.size,
                "checksum_sha256": checksum,
            },
        )

        return version

    @classmethod
    @transaction.atomic
    def deactivate_document(
        cls,
        *,
        document,
        actor_user,
        actor_position,
    ) -> LetterDocument:
        cls._ensure_actor(actor_user, actor_position)

        if document is None:
            raise ValidationError("Document is required.")

        document = LetterDocument.objects.select_for_update().get(id=document.id)

        if not document.is_active:
            return document

        document.is_active = False
        document.save(update_fields=["is_active", "updated_at"])

        LetterActionLog.objects.create(
            letter=document.letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=LetterActionType.DOCUMENT_DEACTIVATED,
            description="سند نامه غیرفعال شد.",
            metadata={
                "document_id": str(document.id),
                "document_title": document.title,
            },
        )

        return document
    
    @classmethod
    @transaction.atomic
    def log_document_download(
        cls,
        *,
        version,
        actor_user,
        actor_position=None,
        request=None,
    ):
        document = version.document
        letter = document.letter

        ip_address = None
        user_agent = ""

        if request is not None:
            ip_address = request.META.get("HTTP_X_FORWARDED_FOR")
            if ip_address:
                ip_address = ip_address.split(",")[0].strip()
            else:
                ip_address = request.META.get("REMOTE_ADDR")

            user_agent = request.META.get("HTTP_USER_AGENT", "")

        LetterActionLog.objects.create(
            letter=letter,
            actor_user=actor_user,
            actor_position=actor_position,
            action_type=LetterActionType.DOCUMENT_DOWNLOADED,
            description="سند نامه دانلود شد.",
            metadata={
                "document_id": str(document.id),
                "document_title": document.title,
                "version_id": str(version.id),
                "version_number": version.version_number,
                "original_filename": version.original_filename,
                "file_size": version.file_size,
                "checksum_sha256": version.checksum_sha256,
                "ip_address": ip_address,
                "user_agent": user_agent,
            },
        )

