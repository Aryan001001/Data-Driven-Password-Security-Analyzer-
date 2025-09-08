import string
import random
import math
import matplotlib.pyplot as plt
from collections import Counter

# Function to calculate entropy
def calculate_entropy(password):
    if not password:
        return 0
    freq = Counter(password)
    entropy = 0
    length = len(password)
    for count in freq.values():
        p = count / length
        entropy -= p * math.log2(p)
    return entropy * length

# Function to check character variety
def character_analysis(password):
    categories = {
        'Lowercase': any(c.islower() for c in password),
        'Uppercase': any(c.isupper() for c in password),
        'Digits': any(c.isdigit() for c in password),
        'Special Characters': any(c in string.punctuation for c in password)
    }
    return categories

# Function to evaluate strength and give suggestions
def analyze_password(password):
    suggestions = []
    length = len(password)

    if length < 8:
        suggestions.append("Increase password length to at least 8 characters.")
    categories = character_analysis(password)
    if not categories['Lowercase']:
        suggestions.append("Add lowercase letters.")
    if not categories['Uppercase']:
        suggestions.append("Add uppercase letters.")
    if not categories['Digits']:
        suggestions.append("Include numeric digits.")
    if not categories['Special Characters']:
        suggestions.append("Add special characters like !, @, #, etc.")

    entropy = calculate_entropy(password)

    strength = "Weak"
    if entropy > 60 and length >= 12:
        strength = "Strong"
    elif entropy > 40 and length >= 10:
        strength = "Moderate"

    return {
        "length": length,
        "entropy": entropy,
        "categories": categories,
        "strength": strength,
        "suggestions": suggestions
    }

# Function to visualize entropy trends
def visualize_entropy(passwords, entropies):
    plt.figure(figsize=(10,5))
    plt.plot(passwords, entropies, marker='o')
    plt.xticks(rotation=45)
    plt.title("Password Entropy Analysis")
    plt.xlabel("Passwords")
    plt.ylabel("Entropy")
    plt.tight_layout()
    plt.show()

# Example Usage
if __name__ == "__main__":
    print("=== Data-Driven Password Security Analyzer ===")
    passwords = []
    entropies = []

    for i in range(3):
        pwd = input(f"Enter password {i+1}: ")
        result = analyze_password(pwd)
        print("\nAnalysis Results:")
        print(f"Length: {result['length']}")
        print(f"Entropy: {result['entropy']:.2f}")
        print(f"Strength: {result['strength']}")
        print("Character Variety:")
        for category, present in result['categories'].items():
            print(f"  {category}: {'Yes' if present else 'No'}")
        if result['suggestions']:
            print("Suggestions:")
            for sug in result['suggestions']:
                print(f"  • {sug}")
        else:
            print("Suggestions: No improvements needed.")
        
        passwords.append(pwd)
        entropies.append(result['entropy'])
        print("\n" + "-"*40)

    visualize_entropy(passwords, entropies)
