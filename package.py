"""Export only reviewed public template sources. Never recursively copy the app."""
from pathlib import Path
import hashlib
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
COMMON = ("README.md", "AGENTS.md", "CLAUDE.md", ".env.example", ".gitignore", ".dockerignore")
SOURCES = {
    "nextjs-postgres": ("package.json", "package-lock.json", "next.config.mjs", "Dockerfile", "test.mjs", "app/layout.jsx", "app/page.jsx", "app/api/health/route.js", "app/api/ready/route.js", "lib/readiness.mjs"),
    "node-postgres": ("package.json", "package-lock.json", "Dockerfile", "server.mjs", "test.mjs"),
    "react-fastapi": ("package.json", "package-lock.json", "index.html", "test.mjs", "src/config.mjs", "src/main.jsx", "backend/pyproject.toml", "backend/uv.lock", "backend/Dockerfile", "backend/.dockerignore", "backend/main.py", "backend/test_app.py"),
    "rails-postgres": ("Gemfile", "Gemfile.lock", "Dockerfile", "config.ru", "config/boot.rb", "config/application.rb", "config/environment.rb", "config/routes.rb", "config/database.yml", "app/controllers/application_controller.rb", "app/controllers/health_controller.rb", "test/health_test.rb"),
    "worker-valkey": ("pyproject.toml", "uv.lock", "Dockerfile", "worker.py", "enqueue.py", "test_worker.py"),
}
ROOT_FILES = ("LICENSE", "VERSION", "CHANGELOG.md", "README.md", "CONTRIBUTING.md", "SECURITY.md", "RELEASE.md", "VALIDATION.md", "validate.py", "package.py", ".github/workflows/validate.yml")

def release_files():
    paths = [ROOT / path for path in ROOT_FILES]
    paths += [ROOT / name / path for name, source in SOURCES.items() for path in (*COMMON, *source)]
    for path in paths:
        if any(parent.is_symlink() for parent in [path, *path.parents] if parent != ROOT.parent and ROOT.parent in parent.parents) or not path.is_file() or ROOT.resolve() not in path.resolve().parents:
            raise ValueError(f"Missing or unsafe release source: {path.relative_to(ROOT)}")
    return paths

if __name__ == "__main__":
    target = Path(sys.argv[1])
    if target.exists(): raise SystemExit("Choose a new output path; existing archives are never overwritten.")
    with zipfile.ZipFile(target, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(release_files()):
            entry = zipfile.ZipInfo(str(path.relative_to(ROOT)), date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            entry.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(entry, path.read_bytes())
    print(f"{target}: {hashlib.sha256(target.read_bytes()).hexdigest()}")
