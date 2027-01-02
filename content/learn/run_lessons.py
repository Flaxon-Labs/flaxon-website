"""Run every lesson's code with the installed Flaxon and compare the output shown to readers.

Usage: python content/learn/run_lessons.py [--write]
"""

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CODE = Path(__file__).resolve().parent / "code"
SCRIPTS = {1: "hello.py", 2: "basics.py", 3: "web_python.py", 4: "web.py", 5: "check.py"}
PROJECT_LESSONS = (14, 15, 22, 23)


def run(command, folder, env):
    result = subprocess.run(command, cwd=folder, env=env, capture_output=True, text=True, timeout=120)
    if result.returncode:
        raise SystemExit(f"{command} failed in {folder}:\n{result.stdout}{result.stderr}")
    return result.stdout


def project(folder, number, env, template="fullstack"):
    """Follow the lessons: new project, then add each lesson's models, modules and files."""
    run([sys.executable, "-m", "flaxon", "new", "tasks", "--template", template, "--no-venv"], folder, env)
    root = folder / "tasks"
    models_from = max((n for n in (13, 15, 22, 23) if n <= number and n != 14), default=13)
    models_from = 13 if number == 14 else models_from
    with (root / "models.py").open("a") as models:
        models.write("\n\n" + (CODE / f"{models_from:02d}" / "models_task.py").read_text())
    layers = [n for n in (14, 22, 23, 24, 25, 26, 27) if n <= number] if number >= 22 else [number]
    for layer in layers:
        source = CODE / f"{layer:02d}"
        if (source / "modules").is_dir():
            shutil.copytree(source / "modules", root / "modules", dirs_exist_ok=True)
        for name in ("security.py", "admin.py", "content.py", "dashboard.py"):
            if (source / name).exists():
                shutil.copy(source / name, root / name)
    app = (root / "app.py").read_text()
    feature = "welcome" if template == "fullstack" else "notes"
    mount = f'    app.mount_module({feature}, prefix="/api/{feature}")\n'
    assert mount in app, "The starter's app.py changed; update lesson 14"
    imports, lines = "", ""
    for name in ("tasks", "auth"):
        if (root / "modules" / name / "module.py").exists():
            (root / "modules" / name / "__init__.py").touch()
            imports += f"from modules.{name}.module import {name}\n"
            lines += f'    app.mount_module({name}, prefix="/api/{name}")\n'
    app = app.replace(mount, mount + lines)
    if (root / "dashboard.py").exists():
        line = "    dashboard = configure_admin(app)\n"
        assert line in app, "The starter's app.py changed; update lesson 26"
        imports += "from dashboard import setup_dashboard\n"
        app = app.replace(line, line + "    setup_dashboard(dashboard)\n")
    if (root / "content.py").exists():
        admin = "    dashboard = configure_admin(app)\n"
        assert admin in app, "The starter's app.py changed; update lesson 27"
        imports += "from content import register_content\n"
        app = app.replace(admin, admin + "    register_content(app)\n")
    (root / "app.py").write_text(imports + app)
    for command in ("makemigrations", "migrate"):
        run([sys.executable, "management.py", command], root, env)
    return root


def output(number):
    lesson = CODE / f"{number:02d}"
    env = {**os.environ, "PYTHONPATH": "."}
    env.pop("FLAXON_SECRET_KEY", None)
    with tempfile.TemporaryDirectory() as temporary:
        folder = Path(temporary)
        if number in PROJECT_LESSONS:
            folder = project(folder, number, env)
        elif number in SCRIPTS:
            shutil.copy(lesson / SCRIPTS[number], folder)
            return run([sys.executable, SCRIPTS[number]], folder, env)
        else:
            shutil.copytree(lesson, folder, dirs_exist_ok=True)
        shutil.copy(CODE / "show.py", folder)
        shutil.copy(lesson / "demo.py", folder)
        text = run([sys.executable, "demo.py"], folder, env)
        return "".join(line.rstrip() + "\n" for line in text.splitlines() if " -> " in line)


def backend():
    """The backend-only path: the same task module in the api-db starter, plus its test file."""
    env = {**os.environ, "PYTHONPATH": "."}
    env.pop("FLAXON_SECRET_KEY", None)
    failed = []
    for number in (14, 15):
        with tempfile.TemporaryDirectory() as temporary:
            root = project(Path(temporary), number, env, template="api-db")
            shutil.copy(CODE / "show.py", root)
            shutil.copy(CODE / f"{number:02d}" / "demo.py", root)
            text = run([sys.executable, "demo.py"], root, env)
            actual = "".join(line.rstrip() + "\n" for line in text.splitlines() if " -> " in line)
            if actual != (CODE / f"{number:02d}" / "output.txt").read_text():
                failed.append(f"api-db {number}")
            if number == 14:
                shutil.copy(CODE / "api03" / "test_tasks.py", root / "tests")
                run([sys.executable, "-m", "pytest", "-q"], root, env)
            print(f"backend path, lesson {number} code: {'FAIL' if failed else 'ok'}")
    return failed


def main():
    write = "--write" in sys.argv
    failed = []
    for number in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 28, 29, 30, 31, 32, 33]:
        expected = CODE / f"{number:02d}" / "output.txt"
        actual = output(number)
        if write:
            expected.write_text(actual)
        elif expected.read_text() != actual:
            failed.append(number)
        print(f"lesson {number:02d}: {'written' if write else 'FAIL' if number in failed else 'ok'}")
    failed += backend()
    for number in (24, 25, 26, 27):  # no printed output: build each project and check it loads
        with tempfile.TemporaryDirectory() as temporary:
            env = {**os.environ, "PYTHONPATH": "."}
            env.pop("FLAXON_SECRET_KEY", None)
            root = project(Path(temporary), number, env)
            run([sys.executable, "management.py", "check"], root, env)
            run([sys.executable, "-c", "import app"], root, env)
            print(f"lesson {number}: project loads")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
