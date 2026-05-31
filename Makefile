.PHONY: venv install run build clean

venv:
	python -m venv env

install: venv
	python -m pip install -r requirements.txt

run:
	python main.py

build:
	pyinstaller --onefile --windowed main.spec

clean:
	rd /s /q build || true
	rd /s /q dist || true
	del /f /q *.log || true
	del /f /q *.spec || true
