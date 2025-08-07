import random


MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1
ROWS = 3
COLS = 3
AMOUNT_WON = 0

symbol_count = {
  'A': 2,
  'B': 4,
  'C': 6,
  'D': 8
}

symbol_value = {
  'A': 5,
  'B': 4,
  'C': 3,
  'D': 2
}

def get_winnings(columns, lines, bet, values):
  winnings = 0 
  winning_lines = []
  for line in range(lines):
    symbol = columns[0][line]
    for column in columns:
      symbol_to_check = column[line]
      if symbol != symbol_to_check:
        break
    else:
      winnings += values[symbol] * bet
      winning_lines.append(line + 1)
      
  return winnings, winning_lines

def get_slot_machine_spin(rows, cols, symbols):
  all_symbols = []
  for symbol, symbol_count in symbols.items():
    for _ in range(symbol_count):
      all_symbols.append(symbol)
      
  columns = []
  for _ in range(cols):
    column = []
    current_symbols = all_symbols[:]
    for _ in range(rows):
      value = random.choice(current_symbols)
      current_symbols.remove(value)
      column.append(value)
      
    columns.append(column)
    
  return columns
    
def print_slot_machine(columns):
  for row in range(len(columns[0])):
    for i, column in enumerate(columns):
      if i != len(columns) - 1:
        print(column[row], end=" | ")
      else:
        print(column[row], end="")
        
    print()


def deposit():
  while True:
    amount = input("How much will you like to deposit? $")
    if amount.isdigit():
      amount = int(amount)
      if amount > 0:
        break
      else:
        print("Deposit amount must be greater than 0!!!")
    else:
      print("Deposit must be a number!!!")
  
  return amount

def get_number_of_lines():
  while True:
    lines = input("Enter the number of lines you want to bet on (1 - " + str(MAX_LINES) + ")? ")
    if lines.isdigit():
      lines = int(lines)
      if 1 <= lines <= MAX_LINES:
        break
      else:
        print("The number of lines must be between 1 to 3.")
    else:
      print("Deposit amount must be a number!!!")
  
  return lines

def get_bet():
  while True:
    amount = input("How much will you like to bet? $")
    if amount.isdigit():
      amount = int(amount)
      if MIN_BET <= amount <= MAX_BET:
        break
      else:
        print(f"Minimum bet is ${MIN_BET} and max bet is ${MAX_BET}!!!")
    else:
      print("Bet amount must be a number!!!")
  
  return amount

def spin(balance):
  lines = get_number_of_lines()
  loss = 0
  
  while True:
    bet = get_bet()
    total_bet = bet * lines
    
    if total_bet > balance:
      print(f"Insufficient funds to place bet. Your current balance is: ${balance} ")
    else:
      break
    
  print(f"You are betting ${bet} on {lines} lines. Total bet is: ${total_bet}")
  
  balance -= total_bet
  loss += total_bet
  
  slots = get_slot_machine_spin(ROWS, COLS, symbol_count)
  print_slot_machine(slots)  
  winnings, winning_lines = get_winnings(slots, lines, bet, symbol_value)
  print(f"You won ${winnings}.") 
  loss -= winnings
  print(f"You won on lines:", *winning_lines)
  return balance + winnings, loss, winnings
  
def main():
  balance = deposit()
  n_loss = 0
  n_win = 0
  
  while True:    
    print(f"Current balance is ${balance}")
    
    # Exit if balance is too low to continue
    if balance < MIN_BET:
      print(f"You have run out of money to play.")
      break
    
    spn = input("Press enter to play (q to quit). ")
    if spn.lower() == "q":
      break
    balance, loss, win = spin(balance)
    n_loss += loss
    n_win += win
    
  print(f"You are left with ${balance}")  
  print(f"You are won a total of ${n_win}")  
  print(f"You are lost a total ${n_loss}")  
  
main()