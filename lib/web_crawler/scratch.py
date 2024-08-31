print(["a"] + ["b"])
print(['a'].extend(["b"]))
print(["a", "b"])
print(["a"] + ["b"] == ['a'].extend(["b"]) == ["a", "b"])
