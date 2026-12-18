"""Start one application component with persistent runtime directories."""

import os
import sys


def main():
    commands = {
        "backend": ["uvicorn", "backend.main:app", "--host", "localhost", "--port", "7000"],
        "frontend": ["streamlit", "run", "frontend/app.py", "--server.address", "localhost"],
    }
    if len(sys.argv) != 2 or sys.argv[1] not in commands:
        raise SystemExit("Usage: python service.py {backend|frontend}")

    for name, default in {
        "HOME": "/var/lib/anonymizerpro/home",
        "XDG_CACHE_HOME": "/var/lib/anonymizerpro/cache",
        "TMPDIR": "/var/lib/anonymizerpro/tmp",
        "PYTHONPYCACHEPREFIX": "/var/lib/anonymizerpro/pycache",
    }.items():
        if not os.environ.get(name):
            os.environ[name] = default
    os.execv(sys.executable, [sys.executable, "-m", *commands[sys.argv[1]]])


if __name__ == "__main__":
    main()
