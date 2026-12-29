import csv

print('Welcome to Tennis analyze')
print('We will do some analysis on Wimbledon and French Open Men\'s champions')
print('Please see the file analysis.dat for the results')


def printline(reportline):
  filename = 'analysis.dat'
  
  with open(filename, mode ='a') as file:
    file.write(reportline)

def printtable(table):
   
  
  filename = 'analysis.dat'

  with open(filename, mode ='a') as file:
    allkeys = list(table[0].keys())

    keysline = ''
    for key in allkeys:
      keysline = keysline + key + (20 - len(key))*' '
      
    file.write(keysline + '\n')

    for data in table:
      
      valuesline = ''
      for values in data.values():
        valuesline = valuesline + str(values) + (20-len(str(values)))*' '

      file.write(valuesline + '\n')


def initialize():
  filename = 'analysis.dat'

  with open(filename, mode ='w') as file:
    file.write('Analysis: \n')


def printset(winnerset):
   
  filename = 'analysis.dat'

  with open(filename, mode ='a') as file:
    for winner in winnerset:
       file.write(winner + ' , ')
    file.write('\n\n')



def readcsvdata(tournamentname):
  filename = tournamentname + '.csv'
  
  with open(filename, mode ='r') as file:
    csvFile = csv.DictReader(file)
    tournament_data = list(csvFile)

  return tournament_data

  
  
def analyze(tname, tdata):
 
  winnerslist = []
  
  for winner in tdata:
    winnerslist.append(winner['Champion'])

  
  winnersset = set(winnerslist)
  printline('')
  printline('')
  printline('Reporting for ' + tname + '\n' )
  printline('Total Winners : ' + str(len(winnerslist)) + '\n')
  printline('Unique Winners : ' + str(len(winnersset)) + '\n')

  winnersinfolist = []  
  for player in winnersset:
     
    playerinfo = {}
    slctd = [chosen for chosen in tdata if chosen['Champion'] == player]
   
    playerinfo['Name'] = player
    playerinfo['Country'] = slctd[0]['Country']
    playerinfo['Won (Frequency)'] = len(slctd)
    playerinfo['Won (Years)'] = []
    for aa in slctd:
      playerinfo['Won (Years)'].append(aa['Year'])

    winnersinfolist.append(playerinfo)

  printtable(winnersinfolist)

  mtowinnersset = set()

  for player in winnersset:
    mtowinnersset.add(player)

  for player in winnersset:
    slctd = [chosen for chosen in winnersinfolist if chosen['Name'] == player]
    if slctd[0]['Won (Frequency)'] == 1:
      mtowinnersset.remove(player)

  return winnersset, mtowinnersset



def companalysis(winnerset1, winnerset2):

  winnerseor = winnerset1 | winnerset2
  winnersboth = winnerset1 & winnerset2
  winnersonce = winnerset1 - winnerset2
  winnerstwice = winnerset2 - winnerset1
  winnersonenotboth = winnerset1 ^ winnerset2

  printline('Winners Either/Or: ' + str(len(winnerseor)) + '\n')
  printline('These people are: \n')
  printset(winnerseor)
  
  printline('Winners of Both: ' + str(len(winnersboth)) + '\n')
  printline('These people are: \n')
  printset(winnersboth)
  
  printline('Winners only once but not both: ' + str(len(winnersonenotboth)) + '\n')

  printline('These people are: \n')
  printset(winnersonenotboth)

  
  printline('Winners of Wimbeldon: ' + str(len(winnersonce)) + '\n')
  printline('These people are: \n')
  printset(winnersonce)

  
  printline('Winners of French Open: ' + str(len(winnerstwice)) + '\n')
  printline('These people are: \n')
  printset(winnerstwice)


initialize()


wimdata = readcsvdata('Wimbledon')
fodata = readcsvdata('FrenchOpen')

wimwinners, wimmtowinners = analyze('Wimbledon', wimdata)
fowinners, fomtowinners = analyze('French Open', fodata)
companalysis(wimwinners, fowinners)