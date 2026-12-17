def gc_content(seq):
    """Return the GC content of seq as a percentage (0 to 100), not rounded."""
    if len(seq) == 0:
        raise ValueError('Cannot calculate GC content of an empty sequence')
    g_count = seq.count('G')
    c_count = seq.count('C')
    return (g_count + c_count) / len(seq) * 100

def validate(seq):
    """Raise ValueError if seq has any letter other than A, C, G or T."""
    for i in range(len(seq)):
        base = seq[i]
        if base != 'A' and base != 'C' and base != 'G' and base != 'T':
            raise ValueError(f'Invalid base {base!r} at position {i}')

def clean_sequence(text):
    """Remove all whitespace from text and return it in uppercase."""
    return ''.join(text.split()).upper()


def validate(seq):
    """Raise ValueError if seq has any letter other than A, C, G or T."""
    for i in range(len(seq)):
        base = seq[i]
        if base != 'A' and base != 'C' and base != 'G' and base != 'T':
            raise ValueError(f'Invalid base {base!r} at position {i}')


def count_bases(seq):
    """Return a dictionary with the number of A, C, G and T in seq."""
    return {
        'A': seq.count('A'),
        'C': seq.count('C'),
        'G': seq.count('G'),
        'T': seq.count('T'),
    }


def gc_content(seq):
    """Return the GC content of seq as a percentage (0 to 100), not rounded."""
    if len(seq) == 0:
        raise ValueError('Cannot calculate GC content of an empty sequence')
    g_count = seq.count('G')
    c_count = seq.count('C')
    return (g_count + c_count) / len(seq) * 100


def complement(seq):
    """Return the complement of seq (A<->T, C<->G), in the same order."""
    result = ''
    for base in seq:
        if base == 'A':
            result += 'T'
        elif base == 'T':
            result += 'A'
        elif base == 'G':
            result += 'C'
        elif base == 'C':
            result += 'G'
        else:
            raise ValueError(f'Invalid base {base!r}')
    return result


def reverse_complement(seq):
    """Return the reverse complement of seq."""
    result = ''
    for base in seq:
        if base == 'A':
            result = 'T' + result
        elif base == 'T':
            result = 'A' + result
        elif base == 'G':
            result = 'C' + result
        elif base == 'C':
            result = 'G' + result
        else:
            raise ValueError(f'Invalid base {base!r}')
    return result


def transcribe(seq):
    """Return the RNA version of seq (every T becomes U)."""
    return seq.replace('T', 'U')


def find_start_codon(seq):
    """Return the index of the first ATG in seq, or None if there is none."""
    position = seq.find('ATG')
    if position == -1:
        return None
    return position
