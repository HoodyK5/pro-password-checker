#!/usr/bin/env python3

import re
import math
from getpass import getpass

def calculate_entropy(password):
    pool = 0

    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"[0-9]", password):
        pool += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        pool += 32
    if " " in password:
        pool += 1  # space adds complexity (passphrase style)

    if pool == 0:
        return 0

    return len(password) * math.log2(pool)


def calculate_score(password):
    score = 0
    feedback = []
    length = len(password)

    # 🔹 Length scoring (max 40)
    if length >= 20:
        score += 40
    elif length >= 14:
        score += 30
    elif length >= 10:
        score += 20
    else:
        score += 5
        feedback.append("Use longer passwords (try 12+ characters)")

    # 🔹 Character variety (max 40)
    if re.search(r"[a-z]", password):
        score += 10
    else:
        feedback.append("Add lowercase letters")

    if re.search(r"[A-Z]", password):
        score += 10
    else:
        feedback.append("Add uppercase letters")

    if re.search(r"[0-9]", password):
        score += 10
    else:
        feedback.append("Include numbers")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 10
    else:
        feedback.append("Include special characters")

    # 🔹 Space bonus (passphrase boost)
    if " " in password:
        score += 10

    # 🔹 Penalties
    if re.search(r"(.)\1\1", password):
        score -= 10
        feedback.append("Avoid repeated characters")

    if password.lower() in ["password", "123456", "qwerty"]:
        score -= 30
        feedback.append("Avoid common passwords")

    # Clamp
    score = max(0, min(100, score))

    return score, feedback


def strength_label(score):
    if score < 30:
        return "Very Weak 🔴"
    elif score < 50:
        return "Weak 🟠"
    elif score < 70:
        return "Moderate 🟡"
    elif score < 90:
        return "Strong 🟢"
    else:
        return "Very Strong 🔥"


def main():
    print("=" * 50)
    print("   ADVANCED PASSWORD STRENGTH CHECKER")
    print("=" * 50)

    password = getpass("Enter password (spaces allowed): ")

    score, feedback = calculate_score(password)
    entropy = calculate_entropy(password)

    print("\n Strength Score: {}%".format(score))
    print(" Strength Level:", strength_label(score))
    print(" Entropy: {:.2f} bits".format(entropy))

    print("=" * 50)

    if " " in password:
        print("💡 Passphrase detected (good practice!)")

    if feedback:
        print("\n⚠️ Suggestions:")
        for f in feedback:
            print(" -", f)
    else:
        print("\n✅ Excellent password!")

    print("=" * 50)


if __name__ == "__main__":
    main()
