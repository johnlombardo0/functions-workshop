def calculate_average_word_length(sentence):
     words = sentence.split()
     average_length = sum(len(word) for word in words) / len(words)
     return average_length


def find_most_frequent_letter(sentence):
    letter_counts = [letter.lower() for letter in sentence if letter.isalpha()]
    if not letter_counts:
        return None
    number_of_letters = {}
    for letter in letter_counts:
        if letter in number_of_letters:
            number_of_letters[letter] += 1
        else:
            number_of_letters[letter] = 1
    return max(number_of_letters, key=number_of_letters.get)
sentence = input("Enter your sentence: ")
result = find_most_frequent_letter(sentence)
print(result)  # Output: l



def print_sentence_report(sentence, most_frequent_letter, average_word_length):
    print("------")
    print("Sentence: ", sentence)
    print("Most frequent letter: ", most_frequent_letter)
    print("Average word length: ", average_word_length)


def main():
    most_frequent_letter = find_most_frequent_letter(sentence)
    average_word_length = calculate_average_word_length(sentence)
    print_sentence_report(sentence, most_frequent_letter, average_word_length)


if __name__ == "__main__":
                # if you run python sentence-statistics.py, then this is true
        main()

