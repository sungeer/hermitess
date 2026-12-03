# hermitess

*A task worker threads pool built with Celery.*

## Installation

clone:
```
$ git clone git@github.com:sungeer/hermitess.git
$ cd hermitess
```
create & activate virtual env then install dependency:

with venv/virtualenv + pip:
```
$ python -m venv env  # use `python3 ...` for Python3 on Linux & macOS
$ source env/bin/activate  # use `env\Scripts\activate` on Windows
$ pip install -r requirements.txt
```
then run:
```
celery -A src.main:app worker --pool=threads --concurrency=8 --loglevel=INFO
```

`--pool=threads` and `--concurrency` will override the default values in the code.

## License

This project is licensed under the MIT License (see the
[LICENSE](LICENSE) file for details).
