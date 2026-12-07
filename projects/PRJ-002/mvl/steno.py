"""Two null probes that compress characters, not concepts.

shorthand: stenographic vowel dropping inside words longer than three letters ("model" -> "mdl").
morse: International Morse code, letters separated by spaces and words by " / ".
Both are expected to cost as many tokens as the prose or more: a tokenizer already gives the
frequent words of a language one token each, and a shortened word is a rare string.
"""
import re

MORSE = {
    "a": ".-", "b": "-...", "c": "-.-.", "d": "-..", "e": ".", "f": "..-.", "g": "--.", "h": "....", "i": "..",
    "j": ".---", "k": "-.-", "l": ".-..", "m": "--", "n": "-.", "o": "---", "p": ".--.", "q": "--.-", "r": ".-.",
    "s": "...", "t": "-", "u": "..-", "v": "...-", "w": ".--", "x": "-..-", "y": "-.--", "z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-", "5": ".....", "6": "-....",
    "7": "--...", "8": "---..", "9": "----.", ".": ".-.-.-", ",": "--..--", ":": "---...", "-": "-....-",
    "/": "-..-.", "(": "-.--.", ")": "-.--.-", "=": "-...-", "+": ".-.-.", "'": ".----.",
}


def shorthand(text):
    def short(m):
        w = m.group(0)
        if len(w) <= 3:
            return w
        return w[0] + re.sub(r"[aeiouAEIOU]", "", w[1:])
    return re.sub(r"[A-Za-z]+", short, text)


def morse(text):
    out = []
    for line in text.splitlines():
        words = [" ".join(MORSE[c] for c in w.lower() if c in MORSE) for w in line.split()]
        out.append(" / ".join(w for w in words if w))
    return "\n".join(out)
