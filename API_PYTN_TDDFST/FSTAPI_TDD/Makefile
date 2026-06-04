run:

	@uvicorn store.main:app --reload

test:
	@poetry run pytest

test-maching:
	@poetry run pytest -k -s -rx ${K} --pdb store ./test/