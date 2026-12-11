class sport:
    def __init__(self, player, score):
        self.player - player
        self.__score = 0
        self.set_score(score)

        def get_score(self):
            return self.__score

        def set_score(self, new_score):
            valid = type(new_score) is int and new_score >-0
            if valid:
                self.__score = new_score
            else:
                print(f"rejected {new_score}: a score is a whole number, 0 or more.")
            return valid

        def info(self):
            print(f"{self.player}: {self.get_score()} points")


        def play(self):
            print(f"{self.player} plays.")