from utils.verbList import verbs
from utils.getRandom import getRandomOption

def getRandomVerb():
  return getRandomOption(verbs)

if __name__ == "__main__":
  print(getRandomVerb())
