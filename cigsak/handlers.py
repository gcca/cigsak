from sanic import Blueprint
from sanic.request import Request
from sanic.response import HTTPResponse, raw, text

# datetime
# --------

bp_datetime = Blueprint("datetime", url_prefix="/dt")


@bp_datetime.get("/id.s")
async def dtid(_: Request) -> HTTPResponse:
    from datetime import datetime, timezone

    dt = datetime.now(timezone.utc)
    s = dt.strftime("%y%m%d%H%M%S")

    return text(s)


# mermaid
# -------

bp_mermaid = Blueprint("mermaid", url_prefix="/mmd")


@bp_mermaid.post("/to.png")
async def mmd_to_png(request: Request) -> HTTPResponse:
    body = request.body

    if not body:
        return text("error: Empty file", 400)

    import subprocess

    try:
        process = subprocess.run(
            [
                "mmdc",
                "-i",
                "-",
                "-o",
                "-",
                # "--pdfFit",
                "-e",
                "png",
                "--puppeteerConfigFile",
                "/app/puppeteer.json",
            ],
            input=body,
            capture_output=True,
            check=True,
        )
        return raw(
            process.stdout,
            content_type="image/png",
            headers={
                "Content-Disposition": 'attachment; filename="output.png"'
            },
        )
    except subprocess.CalledProcessError as e:
        return text(f"error: {e}", 500)


@bp_mermaid.post("/to.png/<str:mmd_url>")
async def mmd_to_png_from_url(_: Request, mmd_url: str) -> HTTPResponse:
    import subprocess

    import aiohttp

    async with aiohttp.ClientSession() as session:
        async with session.get(mmd_url) as resp:
            if resp.status != 200:
                return text("error: Failed to fetch image", 400)
            body = await resp.text()

    try:
        process = subprocess.run(
            [
                "mmdc",
                "-i",
                "-",
                "-o",
                "-",
                # "--pdfFit",
                "-e",
                "png",
                "--puppeteerConfigFile",
                "/app/puppeteer.json",
            ],
            input=body,
            capture_output=True,
            check=True,
        )
        return raw(
            process.stdout,
            content_type="image/png",
            headers={
                "Content-Disposition": 'attachment; filename="output.png"'
            },
        )
    except subprocess.CalledProcessError as e:
        return text(f"error: {e}", 500)
