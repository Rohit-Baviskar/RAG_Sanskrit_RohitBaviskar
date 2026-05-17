
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

def devanagari_to_itrans(text):
    return transliterate(text, sanscript.DEVANAGARI, sanscript.ITRANS)
