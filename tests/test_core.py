import pytest
from seqtool.core import (
    clean_sequence,
    validate,
    count_bases,
    gc_content,
    complement,
    reverse_complement,
    transcribe,
    find_start_codon,
) 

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

def test_clean_sequence():
    assert clean_sequence('  atg\nc ') == 'ATGC'

def test_validate_accepts_good_sequence():
    validate('ATGC')

def test_count_bases():
    assert count_bases('AATG') == {'A': 2, 'C': 0, 'G': 1, 'T': 1}

def test_complement():
    assert complement('ATGC') == 'TACG'

@pytest.mark.parametrize('seq, expected', [
    ('ATGC', 'GCAT'),
    ('GGCA', 'TGCC'),
    ('GAATTC', 'GAATTC'),
])
def test_reverse_complement(seq, expected):
    assert reverse_complement(seq) == expected

def test_round_trip():
    for s in ['ATGC', 'GGCA', 'AAACCCGGG']:
        assert reverse_complement(reverse_complement(s)) == s

def test_transcribe():
    assert transcribe('ATGC') == 'AUGC'

def test_find_start_codon_found():
    assert find_start_codon('CCATGG') == 2

def test_find_start_codon_missing():
    assert find_start_codon('CCCC') is None
