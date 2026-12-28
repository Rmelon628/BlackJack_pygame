#chipの管理

class CHIP:
  def __init__ (self,amount:int):
    if amount < 0:
      raise ValueError("初期チップは０以上に設定されていません．")
    self.amount = amount
  
  def get_amount(self):
    return self.amount

  def show_amount(self):
    print(f"現在の所持チップ:{self.amount}")
  
  def return_chip(self,bet:int,result:str):
    if result == "win":
      money = bet*2
    elif result == "blackjack":
      money = int(bet * 2.5)
    elif result =="draw":
      money = bet
    elif result == "lose":
      money = 0
    else:
      raise ValueError("引数が不明でした．") #game.pyを作るときに分かりやすくしたい．

    self.amount+=money
    return money
    