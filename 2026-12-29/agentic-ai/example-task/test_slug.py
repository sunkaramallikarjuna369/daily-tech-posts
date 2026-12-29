from slug import slugify


def test_words_and_punctuation():
    assert slugify("Hello, World!") == "hello-world"


def test_extra_spaces():
    assert slugify("  Agents   need tests ") == "agents-need-tests"
