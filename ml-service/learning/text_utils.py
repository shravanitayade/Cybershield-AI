def clean_text(message):
    return message.strip().lower()


def count_words(message):
    return len(message.split())