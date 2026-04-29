"""regex test package"""

from regex.models import Analizer


def test_sentences_count():
    analizer = Analizer()
    analizer.text = "test. test test. test? test. test test!"

    analizer.analize()

    assert analizer.report.sentences_count == 5


def test_narrative_count():
    analizer = Analizer()
    analizer.text = "test. test test. test? test. test test!"

    analizer.analize()

    assert analizer.report.narrative_count == 3


def test_interrogative_count():
    analizer = Analizer()
    analizer.text = "test? test test. test? test. test test!"

    analizer.analize()

    assert analizer.report.interrogative_count == 2


def test_imperative_count():
    analizer = Analizer()
    analizer.text = "test. test test! test? test. test. test!"

    analizer.analize()

    assert analizer.report.imperative_count == 2


def test_sentence_avg_len():
    analizer = Analizer()
    analizer.text = "test. test testtt! testt? testtt. testtt. test!"

    analizer.analize()

    assert analizer.report.sentence_chars_avg_len == 6


def test_word_avg_len():
    analizer = Analizer()
    analizer.text = "test. test testtt! testt? testtt. testtt. test!"

    analizer.analize()

    assert analizer.report.word_chars_avg_len == 5


def test_emoji_count():
    analizer = Analizer()
    analizer.text = "test. :) :-( :[] :() : - :- ;) [] test testtt! testt? testtt. testtt. test!"

    analizer.analize()

    assert analizer.report.emoji_count == 5


def test_consonant_lower_words():
    analizer = Analizer()
    analizer.text = "test. otest testtt! Testt? atesttt. etesttt. itest!"

    analizer.analize()

    assert len(analizer.report.consonant_lower_words) == 2
    assert "test" in analizer.report.consonant_lower_words
    assert "testtt" in analizer.report.consonant_lower_words


def test_car_numbers():
    analizer = Analizer()
    analizer.text = "test. otest testtt! 1234 AA-1 1234AA4 1234 AA1 4321 BB-2 Testt? atesttt. etesttt. itest!"

    analizer.analize()

    assert len(analizer.report.car_numbers) == 2
    assert "1234 AA-1" in analizer.report.car_numbers
    assert "4321 BB-2" in analizer.report.car_numbers


def test_min_words_count():
    analizer = Analizer()
    analizer.text = "test. otest testtt! 1234 AA-1 1234AA4 1234 AA1 4321 BB-2 abc Testt? atesttt. etesttt. itest!"

    analizer.analize()

    assert analizer.report.min_len_words_count == 2


def test_comma_words():
    analizer = Analizer()
    analizer.text = "test. otest, testtt! 1234 AA-1, 1234AA4 1234 AA1, 4321 BB-2 abc Testt? atesttt. etesttt. itest!"

    analizer.analize()

    assert len(analizer.report.comma_words) == 3
    assert "otest" in analizer.report.comma_words
    assert "AA-1" in analizer.report.comma_words
    assert "AA1" in analizer.report.comma_words


def test_max_y_word():
    analizer = Analizer()
    analizer.text = "test. otest, testtt! yword yyword 1234 AA-1, 1234AA4 1234 AA1, 4321 BB-2 abc Testt? atesttt. etesttt. itest!"

    analizer.analize()

    assert analizer.report.max_y_word == "yyword"
