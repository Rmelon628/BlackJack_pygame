#chipの管理
class CHIP:
  def __init__ (self,amount:int):
    if amount < 0:
      print("初期チップは０以上にしてください．")
    self.amount = amount
  
  def get_amount(self) -> int:
    return self.amount

  def show_amount(self):
    print("現在の所持チップ:{self.amount}")
  
  def bet_game(self,bet:int)->int:
      if bet<=0:
        print("賭け金は一以上にしてください．")
      if bet>self.amount:
        print("所持チップが足りません．")
      self.amount-=bet
      return bet
  def return_chip(self,bet:int,result:str) -> int:
    if result == "win":
      money = bet*2
    elif result == "blackjack":
      money = int(bet * 2.5)
    elif result =="draw":
      money = bet
    elif result == "lose":
      money = 0
    else:
      print("引数が不明でした．") #game.pyを作るときに分かりやすくしたい．

    self.amount+=money
    return money
    