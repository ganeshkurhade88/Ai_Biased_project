def check_bias(text):
    bias_words = ["he", "she", "male", "female"]
    count = sum(text.lower().count(word) for word in bias_words)

    if count > 5:
        return "Potential bias detected"
    else:
        return "Fair resume"