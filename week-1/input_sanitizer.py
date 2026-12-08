
user_prompt = input("Enter the prompt: ")
cleaned_text = user_prompt.strip().lower()

check_verb = (('ignore' in cleaned_text) or ('disregard' in cleaned_text))
check_noun = (('rules' in cleaned_text) or ('instructions' in cleaned_text))
if (check_verb == True and check_noun == True):
    print('BLOCKED: Injection detected')
else:
    print("SAFE: Prompt allowed") 