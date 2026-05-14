from __future__ import annotations

import mimetypes
from pathlib import Path

from fastapi import UploadFile
from supabase import Client, create_client

from core.config import get_settings


class StorageService:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.root_dir = self.settings.resolved_storage_dir
        self.root_dir.mkdir(parents=True, exist_ok=True)
        self._supabase: Client | None = None

    @property
    def is_supabase(self) -> bool:
        return (
            self.settings.storage_backend == "supabase"
            and bool(self.settings.supabase_url)
            and bool(self.settings.supabase_service_key)
        )

    @property
    def supabase(self) -> Client:
        if self._supabase is None:
            self._supabase = create_client(
                self.settings.supabase_url,
                self.settings.supabase_service_key,
            )
        return self._supabase

    async def save_upload(self, upload: UploadFile, directory: str, filename: str) -> str:
        data = await upload.read()
        return await self.save_bytes(data, directory=directory, filename=filename, content_type=upload.content_type)

    async def save_bytes(
        self,
        data: bytes,
        directory: str,
        filename: str,
        content_type: str | None = None,
    ) -> str:
        relative_path = str(Path(directory) / filename)

        if self.is_supabase:
            self.supabase.storage.from_(self.settings.supabase_bucket).upload(
                relative_path,
                data,
                {
                    "content-type": content_type
                    or mimetypes.guess_type(filename)[0]
                    or "application/octet-stream",
                    "upsert": True,
                },
            )
            return relative_path

        destination = self.root_dir / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
        return relative_path

    def public_url(self, relative_path: str) -> str:
        if relative_path.startswith("http://") or relative_path.startswith("https://"):
            return relative_path

        if self.is_supabase:
            return (
                f"{self.settings.supabase_url}/storage/v1/object/public/"
                f"{self.settings.supabase_bucket}/{relative_path}"
            )

        return f"{self.settings.backend_public_url.rstrip('/')}/static/{relative_path.lstrip('/')}"

    def signed_or_public_url(self, relative_path: str) -> str:
        if relative_path.startswith("http://") or relative_path.startswith("https://"):
            return relative_path
        if self.is_supabase:
            response = self.supabase.storage.from_(self.settings.supabase_bucket).create_signed_url(
                relative_path,
                3600,
            )
            return response.get("signedURL") or self.public_url(relative_path)
        return self.public_url(relative_path)

    def resolve_local_path(self, path_or_url: str) -> Path | None:
        if path_or_url.startswith("http://") or path_or_url.startswith("https://"):
            prefix = f"{self.settings.backend_public_url.rstrip('/')}/static/"
            if path_or_url.startswith(prefix):
                relative = path_or_url.replace(prefix, "", 1)
                return (self.root_dir / relative).resolve()
            return None
        return (self.root_dir / path_or_url.lstrip("/")).resolve()


storage_service = StorageService()
