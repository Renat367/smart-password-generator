#!/usr/bin/env python3
"""
Smart Password Generator
Güclü, təhlükəsiz və yadda qalan şifrələr yaradan CLI aləti.
"""

import argparse
import secrets
import string
import sys


def generate_password(
    length: int = 16,
    use_uppercase: bool = True,
    use_lowercase: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
    exclude_ambiguous: bool = False,
) -> str:
    """Güclü şifrə yaradır."""
    chars = ""

    if use_lowercase:
        chars += string.ascii_lowercase
    if use_uppercase:
        chars += string.ascii_uppercase
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += "!@#$%^&*()-_=+[]{}|;:,.<>?/"

    if exclude_ambiguous:
        # Oxşar əlifləri çıxar (0, O, l, 1, I)
        ambiguous = "0Ol1I"
        chars = "".join(c for c in chars if c not in ambiguous)

    if not chars:
        raise ValueError("Heç bir karakter seti seçilməyib!")

    # Şifrənin hər kateqoriyadan ən azı bir karakteri olduğundan əmin ol
    password = []
    categories = []

    if use_lowercase:
        categories.append(string.ascii_lowercase)
    if use_uppercase:
        categories.append(string.ascii_uppercase)
    if use_digits:
        categories.append(string.digits)
    if use_symbols:
        categories.append("!@#$%^&*()-_=+[]{}|;:,.<>?/")

    # Hər kateqoriyadan bir dənə mütləq əlavə et
    for cat in categories:
        if exclude_ambiguous:
            cat = "".join(c for c in cat if c not in "0Ol1I")
        if cat:
            password.append(secrets.choice(cat))

    # Qalan hissəni doldur
    remaining = length - len(password)
    if remaining > 0:
        password += [secrets.choice(chars) for _ in range(remaining)]

    # Qarışdır
    secrets.SystemRandom().shuffle(password)

    return "".join(password)


def estimate_strength(password: str) -> str:
    """Şifrənin güclülüyünü təxmin edən sadə funksiya."""
    score = 0
    length = len(password)

    if length >= 12:
        score += 2
    elif length >= 8:
        score += 1

    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?/" for c in password):
        score += 2

    if score >= 6:
        return "🔥 Çox güclü"
    elif score >= 4:
        return "✅ Güclü"
    elif score >= 2:
        return "⚠️ Orta"
    else:
        return "❌ Zəif"


def main():
    parser = argparse.ArgumentParser(
        description="Güclü və təhlükəsiz şifrə yaradan Smart Password Generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Nümunələr:
  python password_generator.py
  python password_generator.py -l 20
  python password_generator.py -l 16 --no-symbols
  python password_generator.py -n 5 -l 14
  python password_generator.py --exclude-ambiguous
        """,
    )

    parser.add_argument(
        "-l", "--length",
        type=int,
        default=16,
        help="Şifrənin uzunluğu (default: 16)",
    )
    parser.add_argument(
        "-n", "--count",
        type=int,
        default=1,
        help="Neçə şifrə yaradılsın (default: 1)",
    )
    parser.add_argument(
        "--no-uppercase",
        action="store_true",
        help="Böyük hərfləri istifadə etmə",
    )
    parser.add_argument(
        "--no-lowercase",
        action="store_true",
        help="Kiçik hərfləri istifadə etmə",
    )
    parser.add_argument(
        "--no-digits",
        action="store_true",
        help="Rəqəmləri istifadə etmə",
    )
    parser.add_argument(
        "--no-symbols",
        action="store_true",
        help="Simvolları istifadə etmə",
    )
    parser.add_argument(
        "--exclude-ambiguous",
        action="store_true",
        help="Oxşar əlifləri çıxar (0, O, l, 1, I)",
    )

    args = parser.parse_args()

    if args.length < 4:
        print("Xəta: Şifrə uzunluğu minimum 4 olmalıdır.", file=sys.stderr)
        sys.exit(1)

    try:
        for i in range(args.count):
            password = generate_password(
                length=args.length,
                use_uppercase=not args.no_uppercase,
                use_lowercase=not args.no_lowercase,
                use_digits=not args.no_digits,
                use_symbols=not args.no_symbols,
                exclude_ambiguous=args.exclude_ambiguous,
            )
            strength = estimate_strength(password)
            print(f"{password}   {strength}")
    except ValueError as e:
        print(f"Xəta: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
