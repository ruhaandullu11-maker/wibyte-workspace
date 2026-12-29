import csv

print("Welcome to the Sports Heros project")
print('We are going to do some analysis on Wimbledon and French Open Men\'s singles champions')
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

  
  winnersset = set(winners_list)

  printline('Reporting for ' + tname + '\n' )
  printline('Total Winners : ' + str(len(winners_list)) + '\n')
  printline('Unique Winners : ' + str(len(winners_set)) + '\n')

  winnersinfolist = []  
  for player in winnersset:
     
    playerinfo = {}
    selected = [chosen for chosen in tdata if chosen['Champion'] == player]
   
    playerinfo['Name'] = player
    playerinfo['Country'] = selected[0]['Country']
    playerinfo['' Won'] = len(selected)
    playerinfo['Years Won'] = []
    for kk in selected:
      playerinfo['Years Won'].append(kk['Year'])

    winners_info_list.append(player_info)

  print_table(winners_info_list)



  mto_winners_set = set()

  for player in winners_set:
    mto_winners_set.add(player)

  for player in winners_set:
    selected = [chosen for chosen in winners_info_list if chosen['Name'] == player]
    if selected[0]['Times Won'] == 1:
      mto_winners_set.remove(player)

  
  return winners_set, mto_winners_set




def comparative_analysis(winner_set1, winner_set2):

  winners_eitheror = winner_set1 | winner_set2
  winners_both = winner_set1 & winner_set2
  winners_only1 = winner_set1 - winner_set2
  winners_only2 = winner_set2 - winner_set1
  winners_onlyone_notboth = winner_set1 ^ winner_set2

  print_line('Winners (Either/Or): ' + str(len(winners_eitheror)) + '\n')
  print_line('These are: \n')
  print_set(winners_eitheror)
  
  print_line('Winners (Both): ' + str(len(winners_both)) + '\n')
  print_line('These are: \n')
  print_set(winners_both)
  
  print_line('Winners (Only 1, not both): ' + str(len(winners_onlyone_notboth)) + '\n')

  print_line('These are: \n')
  print_set(winners_onlyone_notboth)

  
  print_line('Winners (Only Wimbledon, not French Open): ' + str(len(winners_only1)) + '\n')
  print_line('These are: \n')
  print_set(winners_only1)

  
  print_line('Winners (Only French Open, not Wimbledon): ' + str(len(winners_only2)) + '\n')
  print_line('These are: \n')
  print_set(winners_only2)
  

      
initialize()


wimbledon_data = readcsvdata('Wimbledon')
frenchopen_data = readcsvdata('FrenchOpen')

wimbledon_winners, wimbledon_mto_winners = analyze('Wimbledon', wimbledon_data)
frenchopen_winners, frenchopen_mto_winners = analyze('French Open', frenchopen_data)

comparative_analysis(wimbledon_winners, frenchopen_winners)