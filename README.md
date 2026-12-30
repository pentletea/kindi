# Kindi

A terminal game where a message is encrypted with a substitution cipher and you must crack it using frequency analysis.

Encryption is the process of making information unreadable to anyone that isn't authorized to read it. A very early form of encryption was substitution ciphers, which replace letters for others randomly. It was used for centuries, until a mathematician named al-Kindi found a way to crack it. He developed a technique called frequency analysis, where you compare the frequency of letters in the encrypted message to the frequency of letters in other texts written in the same language. In this game you can play with that.

Encryption algorithms nowadays are way more complex and nearly impossible to crack, but this game helps understand how information security evolves.

## How it works

Each round the game picks a random text file from the `./texts` folder and encrypts it with a monoalphabetic substitution cipher: every letter of the alphabet is replaced by another letter, at random, keeping upper and lower case separate. Punctuation and spaces are left untouched.

You never see the key. Your job is to recover the original text by studying which letters appear most often and swapping letters until the message reads correctly. The round is won when every letter is mapped back correctly and the text matches the original.

## Running the game

```bash
python3 kindi.py
```

## Commands


| Command | Action |
|---------|--------|
| `h` | Show the command summary |
| `e` | Show the original encrypted text |
| `f` | Show the frequency of each letter in the current text |
| `g` | Show the general frequency of letters in English |
| `s` | Swap two letters for each other (for example `ab` swaps every `a` with every `b`, case included) |
| `c` | Show the current text with all changes made so far |
| `r` | Restore the text to its original encrypted state |
| `q` | Quit |

## Tips for cracking the cipher

- Start with `f` to see the letter frequencies in the encrypted text, then compare them with `g`, the typical frequencies of English. The most common letter in English is `e`, followed by `t`, `a`, `o` and `i`.
- Use `s` to swap the most frequent encrypted letter with `e` and check the result with `c`. Short words help a lot: a lone letter is usually `a` or `i`, and common two and three letter words are `of`, `to`, `in`, `the`, `and`.
- Swaps are their own inverse, so you can always undo a guess by swapping the same two letters again. If things get messy, `r` resets everything.
- Look for patterns: doubled letters, apostrophes and repeated words narrow the possibilities quickly.
