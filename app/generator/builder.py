
import os, json, ast, textwrap, zipfile
from jinja2 import Environment, FileSystemLoader

TEMPLATE_FILE = "bot_template_aiov3.j2"

def _env(tpl_dir):
    return Environment(loader=FileSystemLoader(tpl_dir), trim_blocks=True, lstrip_blocks=True, autoescape=False)

def render_bot_code(blocks: list, templates_dir: str) -> str:
    blocks = [dict(b) for b in blocks]
    env = _env(templates_dir)
    tpl = env.get_template(TEMPLATE_FILE)
    code = tpl.render(blocks_json=json.dumps(blocks, ensure_ascii=False, indent=2))
    ast.parse(code)
    return code

def export_all(project_dir: str, blocks: list):
    outdir = os.path.join(project_dir, "generated_bot")
    os.makedirs(outdir, exist_ok=True)
    code = render_bot_code(blocks, os.path.join(project_dir, "app", "generator", "templates"))
    with open(os.path.join(outdir, "bot.py"), "w", encoding="utf-8") as f: f.write(code)
    with open(os.path.join(outdir, "requirements.txt"), "w", encoding="utf-8") as f: f.write("aiogram>=3.4,<4\nmagic-filter<2\n")
    with open(os.path.join(outdir, "Dockerfile"), "w", encoding="utf-8") as f:
        f.write(textwrap.dedent('''\
        FROM python:3.11-slim
        WORKDIR /app
        COPY requirements.txt .
        RUN pip install --no-cache-dir -r requirements.txt
        COPY bot.py ./
        ENV PYTHONUNBUFFERED=1
        CMD ["python","-u","bot.py"]
        '''))
    with open(os.path.join(outdir, "README.md"), "w", encoding="utf-8") as f:
        f.write(textwrap.dedent('''\
        # Generated bot
        ## Run
        ```bash
        python -m venv .venv && . .venv/bin/activate
        pip install -r requirements.txt
        export BOT_TOKEN=YOUR_TOKEN
        python bot.py
        ```
        '''))
    zpath = os.path.join(project_dir, "generated_bot.zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for name in ["bot.py", "requirements.txt", "Dockerfile", "README.md"]:
            z.write(os.path.join(outdir, name), arcname=name)
    return outdir, zpath
