bm_python:
	python bm.py

bm_mojo:
	pixi run mojo bm.mojo
	mongoimport --db=benchmarks --collection=tokenizer_results --file=results.ndjson --type=json

bmc_mojo:
	./bm
	mongoimport --db=benchmarks --collection=tokenizer_results --file=results.ndjson --type=json