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
