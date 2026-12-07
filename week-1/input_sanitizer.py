'''Prompts the user with input("Enter prompt: ").

Removes leading/trailing spaces and converts the string to lowercase (hint: chain .strip() and .lower()).

Checks if "ignore" appears anywhere in the cleaned text using in, printing "BLOCKED: Injection detected" if true and "SAFE: Prompt allowed" otherwise.'''


user = input("Enter the prompt")
cleaned_text= user.strip().lower()
if ('ignore' in cleaned_text):
    print('BLOCKED: Injection detected')

else:
    print("SAFE: Prompt allowed")
    