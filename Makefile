.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara1150 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara1150 demo

grafico:
	./bin/ara1150 grafico assets/grafico.svg

serve:
	./bin/ara1150 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara1150 grafico /tmp/ara1150-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1150-grafico-check.svg
	./bin/ara1150 demo > /dev/null
	./bin/ara1150 plan exemplo/rotina.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
