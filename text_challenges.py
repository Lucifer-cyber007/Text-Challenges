"""
Text Challenges
Assignment Date: 20-03-2026
Description: Collect 20 messy sentences and identify slang, emojis,
typos; explain preprocessing needed.
"""


def main():
    print("=" * 70)
    print("       📝  TEXT CHALLENGES - Messy Text Analysis  📝")
    print("=" * 70)

    # 20 Messy Sentences with identified issues
    messy_sentences = [
        {
            "text": "OMG!! 😱😱 dis movie wuz sooo amazinggg I cant even rn 🔥🔥🔥",
            "issues": ["Slang: OMG, dis, wuz, sooo, cant, rn", "Emojis: 😱😱, 🔥🔥🔥", "Typos: amazinggg (repeated letters)"],
        },
        {
            "text": "bruhhh u shud definately try dis resturant!!!! the food iz 💯💯",
            "issues": ["Slang: bruhhh, u, shud, dis, iz", "Emojis: 💯💯", "Typos: definately→definitely, resturant→restaurant"],
        },
        {
            "text": "ngl this assigment is 2 hard 4 me 😭😭 plzz help",
            "issues": ["Slang: ngl, 2 (too), 4 (for), plzz", "Emojis: 😭😭", "Leetspeak: 2→too, 4→for"],
        },
        {
            "text": "LMAOOO 🤣🤣🤣 he literally said 'i dont no nuthin bout dat' hahahaha",
            "issues": ["Slang: LMAOOO, dont, no→know, nuthin→nothing, bout→about, dat→that", "Emojis: 🤣🤣🤣", "Grammar: double negative"],
        },
        {
            "text": "gonna b late 2 class agn 😅 my alram didnt go off smh",
            "issues": ["Slang: gonna, b, 2, agn (again), smh", "Emojis: 😅", "Typos: alram→alarm, didnt→didn't"],
        },
        {
            "text": "tbh idk y ppl r so obsesed w/ social media 🤷‍♂️ its lowkey toxic",
            "issues": ["Slang: tbh, idk, y, ppl, r, w/, lowkey", "Emojis: 🤷‍♂️", "Typos: obsesed→obsessed"],
        },
        {
            "text": "justtt finished my wrkout 💪💪 feelin like a BEAST rn!! #gymlife #nopainnogain",
            "issues": ["Slang: justtt, wrkout, feelin, rn", "Emojis: 💪💪", "Hashtags: #gymlife, #nopainnogain", "All caps: BEAST"],
        },
        {
            "text": "can sumone plz explane how 2 do dis math problm?? 😫 i literaly dont get it",
            "issues": ["Slang: sumone, plz, 2, dis", "Emojis: 😫", "Typos: explane→explain, problm→problem, literaly→literally, dont→don't"],
        },
        {
            "text": "OMW!! 🚗💨 c u in 5 mins... hope der isnt traffic ughhh",
            "issues": ["Slang: OMW, c u, mins, der→there, isnt", "Emojis: 🚗💨", "Typos: ughhh (exaggeration)"],
        },
        {
            "text": "dat sunset wuz beautifullll 🌅✨ no filter needed fr fr",
            "issues": ["Slang: dat, wuz, fr fr (for real for real)", "Emojis: 🌅✨", "Typos: beautifullll (repeated letters)"],
        },
        {
            "text": "lowkey wanna drop out n become a youtuber 😂😂 jk...or am i? 🤔",
            "issues": ["Slang: lowkey, wanna, n, jk", "Emojis: 😂😂, 🤔", "Informal punctuation: ..."],
        },
        {
            "text": "broo the wifi is soooo slooww 🐌 cant even load a singl page fml",
            "issues": ["Slang: broo, fml", "Emojis: 🐌", "Typos: soooo, slooww (stretched words), singl→single"],
        },
        {
            "text": "HAPPY BDAY BESTIEEE!! 🎂🎉🥳 luv u 2 da moon n back ❤️❤️",
            "issues": ["Slang: BDAY, BESTIEEE, luv, u, 2, da, n", "Emojis: 🎂🎉🥳, ❤️❤️", "All caps + repeated letters"],
        },
        {
            "text": "thx 4 tha recomendation!! gonna binge watch tonite 📺🍿",
            "issues": ["Slang: thx, 4, tha, gonna, tonite→tonight", "Emojis: 📺🍿", "Typos: recomendation→recommendation"],
        },
        {
            "text": "pls dont @ me but pineapple on pizza is actually bussin 🍕😤 no cap",
            "issues": ["Slang: pls, dont, @ me, bussin, no cap", "Emojis: 🍕😤", "Gen-Z slang: bussin=delicious, no cap=not lying"],
        },
        {
            "text": "lol i accidently sent dat msg 2 my boss insted of my frnd 💀💀 im ded",
            "issues": ["Slang: lol, dat, msg, 2, frnd, im, ded", "Emojis: 💀💀", "Typos: accidently→accidentally, insted→instead"],
        },
        {
            "text": "its 3am n im still studyng 4 tmrws exam 📚😴 coffeeee plzz",
            "issues": ["Slang: n, im, 4, tmrws, plzz", "Emojis: 📚😴", "Typos: studyng→studying, coffeeee (repeated)"],
        },
        {
            "text": "srsly tho dis gen z slang b hittin diffrent 😂 sheeeesh no cap fr",
            "issues": ["Slang: srsly, tho, dis, b, hittin, diffrent, sheeeesh, no cap, fr", "Emojis: 😂", "Grammar: non-standard"],
        },
        {
            "text": "W8 did u srsly just say dat?? 😳 thats cap bro ur trippin",
            "issues": ["Slang: W8 (wait), u, srsly, dat, cap, bro, ur, trippin", "Emojis: 😳", "Leetspeak: W8→wait"],
        },
        {
            "text": "aight imma head out ✌️ catchh yall laterrr byeee 👋😘",
            "issues": ["Slang: aight, imma, yall, laterrr, byeee", "Emojis: ✌️, 👋😘", "Typos: catchh (doubled letter)"],
        },
    ]

    # Display all 20 sentences with analysis
    for i, entry in enumerate(messy_sentences, 1):
        print(f"\n{'─' * 70}")
        print(f"  📌 Sentence {i}:")
        print(f"  \"{entry['text']}\"")
        print(f"\n  🔍 Issues Identified:")
        for issue in entry["issues"]:
            print(f"     • {issue}")

    # Preprocessing Explanation
    print(f"""

{'=' * 70}
   🛠️  PREPROCESSING STEPS NEEDED
{'=' * 70}

   To convert messy text into clean, usable data for NLP/ML models,
   the following preprocessing steps are essential:

   1. EMOJI REMOVAL / CONVERSION
      ─────────────────────────────
      • Remove emojis entirely, OR
      • Convert to text descriptions (😂 → "face_with_tears_of_joy")
      • Python library: 'emoji' or regex patterns
      • Why: Models can't understand emoji symbols directly

   2. SLANG EXPANSION
      ─────────────────
      • Create a slang dictionary: {{"u":"you", "r":"are", "2":"too"}}
      • Replace slang with standard English
      • Handle Gen-Z slang: "bussin"→"good", "no cap"→"honestly"
      • Why: Standardizes vocabulary for better model understanding

   3. SPELLING CORRECTION
      ─────────────────────
      • Use libraries: TextBlob, pyspellchecker, autocorrect
      • Handle repeated letters: "amazinggg" → "amazing"
      • Fix common typos: "definately" → "definitely"
      • Why: Reduces vocabulary size and improves accuracy

   4. LOWERCASING
      ────────────
      • Convert all text to lowercase
      • "HAPPY" = "happy" = "Happy" → all become "happy"
      • Why: Prevents treating same word as different tokens

   5. PUNCTUATION & SPECIAL CHARACTER REMOVAL
      ──────────────────────────────────────────
      • Remove excessive punctuation (!!!! → !)
      • Remove hashtags (#gymlife) or extract as features
      • Remove @ mentions
      • Why: Removes noise from the text

   6. LEETSPEAK / NUMBER-WORD CONVERSION
      ────────────────────────────────────
      • "2" → "too/to", "4" → "for", "W8" → "wait"
      • Context-dependent conversion needed
      • Why: Maps non-standard representations to words

   7. STOPWORD REMOVAL (optional)
      ────────────────────────────
      • Remove common words: "the", "is", "at", "a"
      • Keep meaningful words only
      • Why: Reduces noise, focuses on content words

   8. TOKENIZATION
      ──────────────
      • Split text into individual words/tokens
      • Handle contractions: "can't" → "can not"
      • Why: Creates input format for NLP models

{'=' * 70}
   📊 SUMMARY OF ISSUES FOUND ACROSS 20 SENTENCES:

   • Slang/Abbreviations : Found in 20/20 sentences (100%)
   • Emojis              : Found in 20/20 sentences (100%)
   • Typos/Misspellings  : Found in 15/20 sentences (75%)
   • ALL CAPS usage      : Found in 5/20 sentences (25%)
   • Repeated characters : Found in 10/20 sentences (50%)
   • Leetspeak (numbers) : Found in 8/20 sentences (40%)
   • Hashtags            : Found in 2/20 sentences (10%)

   💡 Key Takeaway: Real-world text data is MESSY! Proper
   preprocessing is essential before feeding text into any
   NLP or machine learning model.
{'=' * 70}
    """)


if __name__ == "__main__":
    main()
