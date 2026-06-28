from password_generator import generate_password


def main():
    print("=" * 45)
    print("      RANDOM PASSWORD GENERATOR")
    print("=" * 45)

    try:
        length = int(input("Enter password length: "))

        if length < 4:
            print("Password length should be at least 4.")
            return

        use_upper = input("Include Uppercase Letters? (y/n): ").lower() == "y"
        use_lower = input("Include Lowercase Letters? (y/n): ").lower() == "y"
        use_numbers = input("Include Numbers? (y/n): ").lower() == "y"
        use_symbols = input("Include Symbols? (y/n): ").lower() == "y"

        password = generate_password(
            length,
            use_upper,
            use_lower,
            use_numbers,
            use_symbols
        )

        print("\nGenerated Password:")
        print(password)

    except ValueError:
        print("Please enter a valid number.")


if __name__ == "__main__":
    main()