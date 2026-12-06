import pytest
import json
from build_sentences import (get_seven_letter_word, parse_json_from_file, choose_sentence_structure,
                              get_pronoun, get_article, get_word, fix_agreement, build_sentence, structures)
def test_get_seven_letter_word_returns_uppercase(mocker):
    # Mock the input function
    mock_input = mocker.patch("builtins.input", return_value="SEVENTH")

    # Call the function under test
    result = get_seven_letter_word()
    assert result == "SEVENTH"

    # Assert that the input function was called with the correct prompt
    mock_input.assert_called_once_with("Please enter a word with at least 7 letters: ")

def test_get_seven_letter_word_rejects_short_input(mocker):
    mock_input = mocker.patch("builtins.input", return_value="short")

    with pytest.raises(ValueError):
        get_seven_letter_word()

    mock_input.assert_called_once_with("Please enter a word with at least 7 letters: ")


def test_parse_json_from_file(mocker):
    mock_open = mocker.patch(
        "builtins.open",
        mocker.mock_open(read_data='{"words": ["test"]}'),
    )

    result = parse_json_from_file("test.json")

    assert result == {"words": ["test"]}
    mock_open.assert_called_once_with("test.json", "r")

def test_choose_sentence_structure():
    structure = choose_sentence_structure()
    assert structure in structures

def test_get_pronoun():
    pronoun = get_pronoun()
    assert pronoun in ["he", "she", "they", "I", "we"]

def test_get_article():
    article = get_article()
    assert article in ["a", "the"]

def test_get_word():
    word = get_word('B', ['apple', 'banana', 'cherry'])
    assert isinstance(word, str)

def test_fix_agreement():
    sentence = ["he", "quickly", "runs", "a", "big", "dog"]
    fix_agreement(sentence)
    assert sentence[0] == "he"
    assert sentence[3] == "a"  # Assuming no change needed for 'a' in this context

def test_fix_agreement_the_at_start_adds_s_to_verb():
    sentence = ["the", "small", "dog", "quickly", "run"]

    fix_agreement(sentence)

    assert sentence[4] == "runs"

def test_build_sentence(mocker):
    mocker.patch("build_sentences.get_pronoun", return_value="he")
    mocker.patch("build_sentences.get_article", return_value="a")

    structure = ["PRO", "ADV", "VERB", "ART", "ADJ", "NOUN"]
    data = {
        "adverbs": ["quickly"],
        "verbs": ["", "run"],
        "adjectives": ["", "", "eager"],
        "nouns": ["", "", "", "owl"],
    }

    sentence = build_sentence(seed_word="ABCD", structure=structure, data=data)

    assert sentence == "He quickly runs an eager owl"

def test_build_sentence_with_preposition():
    structure = ["ADV", "PREP", "NOUN"]
    data = {
        "adverbs": ["quickly"],
        "prepositions": ["", "near"],
        "nouns": ["", "", "dog"],
    }

    sentence = build_sentence(seed_word="ABC", structure=structure, data=data)

    assert sentence == "Quickly near dog"