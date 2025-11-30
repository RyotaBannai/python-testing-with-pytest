下記コマンドで、pydocの内容をチェック可能。

- `cd playground & python -m doctest example.md`


```python
>>> from sample import add
>>> add(1, 2)
3

```

- `pytest --doctest-modules` は `.py`のdocstringのみチェック。

| 場所                                      | チェック可能か                      |
| ----------------------------------------- | ----------------------------------- |
| Pythonファイルの docstring                | ✔ 一般的                           |
| モジュール docstring                      | ✔                                  |
| クラス docstring                          | ✔                                  |
| 関数 docstring                            | ✔                                  |
| **.rst / .md など外部ドキュメント** | ✔（`doctest.testfile()` で実行） |
| 普通のテキスト                            | ✔（同じく `testfile`）           |
