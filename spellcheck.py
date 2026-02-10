import argparse
from osa import OSA
from consts import VOCABULARY


def check_spelling(word: str, max_distance: int = 2, verbose: bool = True) -> dict:
    word_lower = word.lower()

    if word_lower in VOCABULARY:
        if verbose:
            print(f"'{word}' is spelled correctly!")
        return {"valid": True, "suggestions": []}

    suggestions = []
    for vocab_word in VOCABULARY:
        distance = OSA(word_lower, vocab_word)
        if distance < max_distance:
            suggestions.append((vocab_word, distance))

    suggestions.sort(key=lambda x: (x[1], x[0]))

    if verbose:
        print(f"'{word}' not in vocab.")
        if suggestions:
            print(f"\nSuggestions (edit distance < {max_distance}):")
            for vocab_word, distance in suggestions:
                print(f"  - '{vocab_word}' (distance: {distance})")
        else:
            print(f"\nNo suggestions found within edit distance {max_distance}.")

    return {"valid": False, "suggestions": suggestions}


def demo():
    print(f"\nVocabulary size: {len(VOCABULARY)} words")
    print("Max edit distance for suggestions: < 2")
    print("\nType words to check (or 'quit' to exit)")

    while True:
        try:
            word = input("\nEnter word: ").strip()
            if word.lower() in ("quit", "exit", "q"):
                print("\nGoodbye!")
                break
            if not word:
                continue

            print()
            check_spelling(word, max_distance=2, verbose=True)

        except (EOFError, KeyboardInterrupt):
            print("\n\nGoodbye!")
            break


def batch_demo(words: list[str]):
    print(f"Vocabulary size: {len(VOCABULARY)} words")
    print(f"Checking {len(words)} words...\n")

    for word in words:
        print(f"\nWord: '{word}'")
        check_spelling(word, max_distance=2, verbose=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--words",
        nargs="+",
        help="Words to check (if not provided, runs interactive mode)",
    )

    parser.add_argument(
        "--max-distance",
        type=int,
        default=2,
        help="Maximum edit distance for suggestions (default: 2)",
    )

    parser.add_argument(
        "--demo", action="store_true", help="Run with example misspellings"
    )

    args = parser.parse_args()

    if args.demo:
        demo_words = [
            "teh",  # the (1 transposition)
            "wrk",  # work (1 deletion)
            "pythno",  # python (1 transposition)
            "algoritm",  # algorithm (too far, no suggestions)
            "string",  # correct
            "stirng",  # string (1 transposition)
            "cod",  # code (1 deletion)
            "looop",  # loop (1 insertion)
            "debugg",  # debug (1 insertion)
            "copmuter",  # computer (1 substitution)
        ]
        batch_demo(demo_words)
    elif args.words:
        batch_demo(args.words)
    else:
        demo()
