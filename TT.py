import csv
import random

with open('Skyscrapers.csv', mode ='r') as file:
  csvfile = csv.DictReader(file)
  allcards = list(csvfile)

print('Welcome to the Top Trumps Game, The theme is skyscrapers')
print('Make your choices wisely and try to win all the cards')
print('Click enter to begin')
input()



def displaycard(card):

  maxchar = 0
  for keys in card:
    if len(keys) > maxchar:
      maxchar = len(keys)
  
  for keys in card:
    print(keys, (maxchar - len(keys)) * ' ', ': ', card[keys])
  
def detwinner(m1, m2, order = 1):
  dct = {'player': m1, 'computer': m2}
  va = list(dct.values())
  key = list(dct.keys())
  
  if m1 == m2:
    return 'draw'
  
  else:
    if order == 1:
      return key[va.index(max(va))]
    
    else:
      return key[va.index(min(va))]
    


random.shuffle(allcards)
cpucards = allcards[0::2]
pcards = allcards[1::2]
tabcards = []
gameover = False
chance = 'player'


relkeys = list(allcards[0].keys())
relkeys = relkeys[2::]
mappingdct = {}

for key in relkeys:
  mappingdct[key[0]] = key

input()


while not gameover:
  
  print('Player cards: ', len(pcards), 'Computer cards: ',len(cpucards), 'Table cards: ', len(tabcards))
  
  player = pcards.pop(0)
  cpu = cpucards.pop(0)

  tabcards.append(player)
  tabcards.append(cpu)

  print()
  print(f'It is now the {chance}\'s chance')
  print()
  print('Your card is: ')
  displaycard(player)
  print()

  if chance == 'player':
    chosenkey = input('Choice? (H for height, B for Builtup Area, F for Floors)')
    chance = 'cpu'    

  else:
    chosenkey = random.choice(list(mappingdct.keys()))
    chance = 'player'
  krequested = mappingdct[chosenkey]
  vplayer = player[krequested]
  vcpu = cpu[krequested]
  
  print('Intrested key is...', krequested)
  if chosenkey in ['H','F','B']:
    winner = detwinner(float(vplayer), float(vcpu)) 
  else:
    winner = detwinner(float(vplayer), float(vcpu), 0) 
    
  print('Player ', krequested, 'is', vplayer)
  print('Computer ', krequested, 'is', vcpu)
  print()
  print('Winner is ... ')
  print(winner)
  input() 

  
  if winner == 'player':
    pcards.extend(tabcards)
    tabcards.clear()
  elif winner == 'cpu':
    cpucards.extend(table_cards)
    tabcards.clear()

  if len(pcards) == 0:
    print('Computer Won')
    gameover = True
  elif len(cpucards) == 0:
    print('Player Won')
    gameover = True
