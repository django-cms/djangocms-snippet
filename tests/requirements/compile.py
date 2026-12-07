#!/usr/bin/env python
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

CONFIG_MATRIX = [
    [
        "python3.12",
        "Django>=5.2,<6.0",
        "django-cms>=4.1,<5.0",
        "py312-django52-cms41.txt",
    ],
    [
        "python3.12",
        "Django>=5.2,<6.0",
        "django-cms>=5.0,<5.1.0a1",
        "py312-django52-cms50.txt",
    ],
    [
        "python3.12",
        "Django>=5.2,<6.0",
        "django-cms==5.1.0a1",
        "py312-django52-cms51alpha1.txt",
    ],
    [
        "python3.12",
        "Django>=6.0,<6.1",
        "django-cms>=5.0,<5.1.0a1",
        "py312-django60-cms50.txt",
    ],
    [
        "python3.12",
        "Django>=6.0,<6.1",
        "django-cms==5.1.0a1",
        "py312-django60-cms51alpha1.txt",
    ],
    [
        "python3.13",
        "Django>=5.2,<6.0",
        "django-cms>=5.0,<5.1.0a1",
        "py313-django52-cms50.txt",
    ],
    [
        "python3.13",
        "Django>=5.2,<6.0",
        "django-cms==5.1.0a1",
        "py313-django52-cms51alpha1.txt",
    ],
    [
        "python3.13",
        "Django>=6.0,<6.1",
        "django-cms>=5.0,<5.1.0a1",
        "py313-django60-cms50.txt",
    ],
    [
        "python3.13",
        "Django>=6.0,<6.1",
        "django-cms==5.1.0a1",
        "py313-django60-cms51alpha1.txt",
    ],
    [
        "python3.14",
        "Django>=5.2,<6.0",
        "django-cms>=5.0,<5.1.0a1",
        "py314-django52-cms50.txt",
    ],
    [
        "python3.14",
        "Django>=5.2,<6.0",
        "django-cms==5.1.0a1",
        "py314-django52-cms51alpha1.txt",
    ],
    [
        "python3.14",
        "Django>=6.0,<6.1",
        "django-cms>=5.0,<5.1.0a1",
        "py314-django60-cms50.txt",
    ],
    [
        "python3.14",
        "Django>=6.0,<6.1",
        "django-cms==5.1.0a1",
        "py314-django60-cms51alpha1.txt",
    ],
    [
        "python3.15",
        "Django>=5.2,<6.0",
        "django-cms>=5.0,<5.1.0a1",
        "py315-django52-cms50.txt",
    ],
    [
        "python3.15",
        "Django>=5.2,<6.0",
        "django-cms==5.1.0a1",
        "py315-django52-cms51alpha1.txt",
    ],
    [
        "python3.15",
        "Django>=6.0,<6.1",
        "django-cms>=5.0,<5.1.0a1",
        "py315-django60-cms50.txt",
    ],
    [
        "python3.15",
        "Django>=6.0,<6.1",
        "django-cms==5.1.0a1",
        "py315-django60-cms51alpha1.txt",
    ],
]

if __name__ == "__main__":
    os.chdir(Path(__file__).parent)
    common_args = [
        "uv",
        "pip",
        "compile",
        "requirements.in",
        "--generate-hashes",
        "--custom-compile-command",
        "python tests/requirements/compile.py" + (" " + " ".join(sys.argv[1:]) if sys.argv[1:] else ""),
        *sys.argv[1:],
    ]

    for python, django, cms, filename in CONFIG_MATRIX:
        cmd = [
            *common_args,
            "--python-version",
            python.removeprefix("python"),
            "--upgrade-package",
            django,
            "--upgrade-package",
            cms,
            "--output-file",
            filename,
        ]
        print(" ".join(cmd), flush=True)
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
