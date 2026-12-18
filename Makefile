.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2022 demo
grafico:
	./bin/ara2022 grafico assets/grafico.svg
serve:
	./bin/ara2022 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2022 grafico /tmp/ara2022-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2022-grafico-check.svg
	./bin/ara2022 demo > /dev/null
	./bin/ara2022 plan exemplo/missions.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
