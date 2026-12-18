all: test

test:
	@echo 'Running tests...'
	python3 -m unittest discover -s tests
	@echo 'Tests completed.'

install:
	@echo 'Installing dependencies...'
	pip install -r requirements.txt
	@echo 'Dependencies installed.'

build:
	@echo 'Building project...'
	python3 setup.py build
	@echo 'Project built.'

clean:
	@echo 'Cleaning up...'
	python3 setup.py clean --all
	@echo 'Cleanup complete.'