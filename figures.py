"""Figures (dessins) des exercices : stockage de fichiers image + rendu Markdown.

- Un exercice peut porter ``figures_enonce`` et ``figures_correction`` : listes de
  ``{"id", "url", "legende", "legende_ar", "alt"}``. Absent = aucune figure
  (exercices existants inchangés).
- Les fichiers vivent dans ``<dossier du json>/figures/<sha>.<ext>`` et sont
  servis par ``GET /figures/<nom>`` (l'app les relaie sous ``/api/figures/<nom>``).
- Sécurité : seuls PNG, JPEG et WebP sont acceptés, reconnus par leurs octets
  (pas par l'extension annoncée) ; pas de SVG (risque XSS). 1,5 Mo maximum.
"""
from __future__ import annotations

import hashlib
import io
import re
from pathlib import Path
from typing import Any, Optional

from fastapi import APIRouter, Depends, Header, HTTPException, Request
from fastapi.responses import FileResponse

MAX_BYTES = 1_500_000
NAME_RE = re.compile(r"^[0-9a-f]{16}\.(png|jpg|webp)$")
PUBLIC_PREFIX = "/api/figures/"


def sniff(data: bytes) -> Optional[str]:
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png"
    if data.startswith(b"\xff\xd8\xff"):
        return "jpg"
    if len(data) > 12 and data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "webp"
    return None


def _maybe_compress(data: bytes, ext: str) -> tuple[bytes, str]:
    """Réduit les grosses photos si Pillow est présent (sinon tel quel)."""
    if len(data) < 400_000:
        return data, ext
    try:
        from PIL import Image  # type: ignore
    except ImportError:
        return data, ext
    try:
        img = Image.open(io.BytesIO(data))
        img.thumbnail((1600, 1600))
        out = io.BytesIO()
        if ext == "png" and img.mode in ("1", "L", "P", "LA"):
            img.save(out, "PNG", optimize=True)
        else:
            img.convert("RGB").save(out, "WEBP", quality=82)
            ext = "webp"
        new = out.getvalue()
        return (new, ext) if len(new) < len(data) else (data, ext if new else ext)
    except Exception:
        return data, ext


def _esc(s: str) -> str:
    return re.sub(r"[\[\]\(\)\"\n\r]", " ", s or "").strip()


def with_figures(text: str, figures: Any) -> str:
    """Ajoute les figures à la fin du texte, en Markdown
    ``![légende FR](/api/figures/x.png "légende AR|alt")``. URL hors de
    /api/figures/ ignorée."""
    if not isinstance(figures, list) or not figures:
        return text
    parts = [text.rstrip()] if (text or "").strip() else []
    for f in figures:
        if not isinstance(f, dict):
            continue
        url = str(f.get("url") or "")
        if not url.startswith(PUBLIC_PREFIX) or not NAME_RE.match(url[len(PUBLIC_PREFIX):]):
            continue
        fr = _esc(f.get("legende") or "") or "Figure"
        title = f"{_esc(f.get('legende_ar') or '')}|{_esc(f.get('alt') or '')}"
        parts.append(f'![{fr}]({url} "{title}")')
    return "\n\n".join(parts)


def build_figures_router(root: Path, api_key: str) -> APIRouter:
    folder = root / "figures"
    router = APIRouter(tags=["figures"])

    def require_admin(x_api_key: Optional[str] = Header(default=None)) -> None:
        if not x_api_key or x_api_key != api_key:
            raise HTTPException(401, "Admin auth requise.")

    @router.post("/admin/figures", dependencies=[Depends(require_admin)])
    async def upload(request: Request) -> dict:
        data = await request.body()
        if len(data) > MAX_BYTES * 4:
            raise HTTPException(413, "Image trop lourde (max 1,5 Mo).")
        ext = sniff(data)
        if not ext:
            raise HTTPException(415, "Format refusé : PNG, JPEG ou WebP seulement.")
        data, ext = _maybe_compress(data, ext)
        if len(data) > MAX_BYTES:
            raise HTTPException(413, "Image trop lourde (max 1,5 Mo).")
        name = f"{hashlib.sha256(data).hexdigest()[:16]}.{ext}"
        folder.mkdir(parents=True, exist_ok=True)
        p = folder / name
        if not p.exists():
            p.write_bytes(data)
        return {"name": name, "url": PUBLIC_PREFIX + name, "bytes": len(data)}

    @router.get("/figures/{name}")
    def serve(name: str):
        if not NAME_RE.match(name):
            raise HTTPException(404, "Figure introuvable.")
        p = folder / name
        if not p.is_file():
            raise HTTPException(404, "Figure introuvable.")
        media = {"png": "image/png", "jpg": "image/jpeg", "webp": "image/webp"}[name.rsplit(".", 1)[1]]
        return FileResponse(p, media_type=media, headers={
            "Cache-Control": "public, max-age=31536000, immutable",
            "X-Content-Type-Options": "nosniff",
        })

    return router
