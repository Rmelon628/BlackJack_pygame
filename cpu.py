# cpuの行動

from management import MANAGEMENT
from chip import CHIP
from deck import DRAW

class CPU:
  def __init__(self,initial_chips:int =1000):
    self.chip= CHIP(initial_chips)
    self.mgmt = MANAGEMENT("cpu")
    self.mgmt.add_your_chip(initial_chips)
    self.is_stand = False

  def reset_hand(self):
    self.mgmt.your_info["cards"] = []
    self.mgmt.your_info["A"] = 0
    self.mgmt.your_info["cards_score"] = 0
    self.current_bet = 0
    self.mgmt.your_info["bet_chip"]=0
  
  def decide_bet (self,base_bet:int=100):
      amount =self.chip.get_amount()
      if amount<=0:
        self.current_bet=0
        return 0
      bet_amount=min(base_bet,amount)
      self.current_bet=self.chip.bet_game(bet_amount)
      self.mgmt.your_info["bet_chip"]=self.current_bet
      return self.current_bet

  def cpu_turn(self,deck:DRAW):
    while self.get_score() < 17:
      mark,value =deck.draw_card()
      status = self.mgmt.add_cards_score(mark,value)
      if  status == "out":
        break

  def get_score(self) -> int:
    return self.mgmt.your_info["cards_score"]
  
def add_cpu(num,initial_chips:int=1000):
  cpus=[]
  if(num>3):
    print(f"cpuの最大人数が不明です.")
    return cpus

  for i in range(num):
    cpu_name = f"cpu{i+1}"
    new_cpu = CPU(initial_chips=initial_chips)
    cpus.append(new_cpu)
  return cpus

