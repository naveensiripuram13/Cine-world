#!/usr/bin/env python
import os
import sys
from pathlib import Path


def ensure_venv_site_packages_on_path() -> None:
	project_root = Path(__file__).resolve().parent
	venv_site_packages = project_root / "venv" / "Lib" / "site-packages"
	if venv_site_packages.exists():
		# Prepend venv site-packages so imports use the project's dependencies
		sys.path.insert(0, str(venv_site_packages))


def main() -> None:
	# Make sure project root and inner app dir are importable
	project_root = Path(__file__).resolve().parent
	cinema_dir = project_root / "cinemaGO"
	if str(project_root) not in sys.path:
		sys.path.insert(0, str(project_root))
	if cinema_dir.exists() and str(cinema_dir) not in sys.path:
		sys.path.insert(0, str(cinema_dir))

	# Prefer the venv packages even if running via the global py launcher
	ensure_venv_site_packages_on_path()

	os.environ.setdefault("DJANGO_SETTINGS_MODULE", "cinemaGO.settings")

	from django.core.management import execute_from_command_line
	execute_from_command_line(sys.argv)


if __name__ == "__main__":
	main()









