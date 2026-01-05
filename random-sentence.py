import random

sentences = ["Nothing beats a Jet2 Holiday!", "What day is this?", "I baked him a cookie- but I eated it..", "Is it future, or is it past?", "Hey, we saw you across the street and really like your vibe.", "You could stop at five or six stores, or just one!", "Love the Mets, babey!", "What are you doing out here?", "Personally I wouldn't be brave enough to wear something like that.", "New: Super Mario? Bros!"]
rand = random.randint(0, len(sentences) - 1)
phrase = sentences[rand]
print("A random little freak approaches you and says \"{}\"".format(sentences[rand]))
