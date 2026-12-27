
""" Implement code for RNA Transcription"""
def to_rna(dna_strand):

    """ Code to get RNA Transcription where 
    G -> C
    C -> G
    T -> A
    A -> U """
    if len(dna_strand) == 0:
        return dna_strand
    result = ""
    for char in dna_strand:
        if char == "G":
            result += "C"
        if char == "C":
            result += "G"
        if char == "T":
            result += "A"
        if char == "A":
            result += "U" 
    return result