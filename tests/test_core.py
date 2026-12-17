import pytest
from seqtool.core import gc_content, validate 

def test_gc_content_half():
    assert gc_content('ATGC') == 50.0

def test_gc_content_all_gc():
    assert gc_content('GGCC') == 100.0

def test_gc_content_none():
    assert gc_content('ATAT') == 0.0

def test_gc_content_one_third():
    assert gc_content('ATG') == pytest.approx(33.33, abs=0.01)

def test_gc_content_empty_raises():
    with pytest.raises(ValueError):
        gc_content('')

def test_validate_reports_bad_letter_and_position():
    with pytest.raises(ValueError) as error:
        validate('ATGCXTAG')
    assert 'X' in str(error.value)
    assert '4' in str(error.value)


