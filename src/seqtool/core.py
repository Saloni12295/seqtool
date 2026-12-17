def gc_content(seq):
    """Return the GC content of seq as a percentage (0 to 100), not rounded."""
    if len(seq) == 0:
        raise ValueError('Cannot calculate GC content of an empty sequence')
    g_count = seq.count('G')
    c_count = seq.count('C')
    return (g_count + c_count) / len(seq) * 100
