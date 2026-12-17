.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1234 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1234 demo
grafico:
	./bin/ara1234 grafico assets/grafico.svg
serve:
	./bin/ara1234 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1234 grafico /tmp/ara1234-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1234-grafico-check.svg
	./bin/ara1234 demo > /dev/null
	./bin/ara1234 simulate exemplo/cenarios.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
