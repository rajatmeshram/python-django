from spellchecker import SpellChecker
class SpellCheckApp:
    def __init__(self):
        self.spell = SpellChecker()

    def corr_text(self,text):
        words = text.split()
        correct_words = []
        for word in words:
            correct_word = self.spell.correction(word)
            if correct_word != word:
                print(f'Correcting: {word} to {correct_word}')
                correct_words.append(correct_word)
        return'' .join(correct_words)

    def run(self):
        print("\n SpellChecker---")
        while True:
            text = input("Enter your text to spell check or q to quit: ")
            if text == 'q':
                print("Quitting")
                break
            corrected_text = self.corr_text(text)
            print('Corrected Text :',{corrected_text})

if __name__ == '__main__':
        app = SpellCheckApp()
        app.run()