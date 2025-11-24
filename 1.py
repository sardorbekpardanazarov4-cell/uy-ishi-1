class Shiritori:
    def __init__(self):
        self.words = []
        self.game_over = False

    def play(self, word):
        # Agar o‘yin tugagan bo‘lsa — yangi so‘z qabul qilinmaydi
        if self.game_over:
            return "game over"

        # Qoida 1: Birinchi harf avvalgi so‘zning oxirgi harfidan boshlansin
        if len(self.words) > 0:
            last_word = self.words[-1]
            if word[0].lower() != last_word[-1].lower():
                self.game_over = True
                return "game over"

        # Qoida 2: So‘z oldin aytilmagan bo‘lsin
        if word in self.words:
            self.game_over = True
            return "game over"

        # Agar hammasi to‘g‘ri bo‘lsa — ro‘yxatga qo‘shamiz
        self.words.append(word)
        return self.words

    def restart(self):
        self.words = []
        self.game_over = False
        return "game restarted"
