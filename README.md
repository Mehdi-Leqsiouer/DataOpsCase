## Pre commit setup

### Install pre-commit
To run checks on each commit :

First set up virtual env

```
python3 -m venv venv
```

```
source venv/bin/activate
```


```
pip install pre-commit
```

Then

```
pre-commit install --config .pre-commit-config.yaml
```

If you want to run pre-commit on all files manually:
```
pre-commit run --all-files --verbose --config .pre-commit-config.yaml
```
