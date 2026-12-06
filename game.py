class MobFacts:
    def __init__(self, fact1, fact2, fact3, fact4, answers):
        self.fact1 = fact1
        self.fact2 = fact2
        self.fact3 = fact3
        self.fact4 = fact4
        self.answers = answers

mob1 = MobFacts("1.This mob is an animal", "2.This mob has pink skin.", "3.This mob is smaller than the player", "4.This mob is a very common mob.", ["Pig", "pig", "PIG" ])
mob2 = MobFacts("1.This mob only exists in minecraft, and does not exist in real life.", "2.This mob is taller then the player.", "3.This mob does not burn in the sun.", "4.This mob can be slayed for a useful resource when beating the game.", ["Enderman", "enderman", "ENDERMAN"])
mob3 = MobFacts("1.This mob does not naturally spawn", "2.This mob is black skinned", "3.This mob exists only indside Minecraft.", "4.This mob is highly dangerous is you are not geared up enough.", ["Wither", "wither", "WITHER" ])
mob4 = MobFacts("1.This mob exists in real life.", "2.This mob is neutral.", "3.This mob can fly", "4.This mob cannot be tamed, but it can be lured.", ["Bee", "bee", "BEE"])
mob5 = MobFacts("1.This mob is an animal.", "2.This mob has a brother in the caves.", "3.This mob is smaller than the player, but can jump.", "4.This mob is hostile.", ["Spider", "spider", "SPIDER" ])
mob6 = MobFacts("1.This mob does not exist in real life, and only in Minecraft.", "2.This mob is purple.", "3.This mob leaves behind a trail of purple.", "4.this mob is very annoying and may not give you any loot beside XP", ["Endermite", "endermite", "ENDERMITE"])
mob7 = MobFacts("1.This mob has a very low percentage to spawn naturally and does not exist in real life.", "2.The key to this mob's natural spawning is a enderman", "3.This mob starts with the letter 'S'.", "4.This mob is slightly smaller than the player.", ["Snow Golem", "snow golem", "SNOW GOLEM" ])
mob8 = MobFacts("1.This mob exists in real life.", "2.This mob is a common mob.", "3.This mob can drop valuable resources that can be crafted into underwater gear", "4.This mob cannot be tamed, but it can be bred.", ["Turtle", "turtle", "TURTLE"])

all_mob_facts = [mob1, mob2, mob3, mob4, mob5, mob6, mob7, mob8]

if __name__ == "__main__":
    all_answers_correct = True
    incorrect_answers = 0
    for fact in all_mob_facts:
        print(fact.fact1)
        print(fact.fact2)
        print(fact.fact3)
        print(fact.fact4)
        answer=input("What is this mob?\n")
        if answer in fact.answers:
            print("Correct!")
        else:
            print("Incorrect")
            all_answers_correct = False
            incorrect_answers = incorrect_answers +1
    if all_answers_correct:
        print("Congratulations! You passed the Minecraft Mob General Knowledge Quiz!")
    if incorrect_answers > 0:
        print("You didn't pass the Minecraft Mob General Knowledge Quiz. Try again!")
