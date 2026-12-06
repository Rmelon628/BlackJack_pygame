# cpuの行動

from management import MANAGEMENT
from deck import DRAW
from chip import CHIP

class CPU:
  def __init__(self,name,initial_chips:int =1000):
    self.name = name
    self.chip= CHIP(initial_chips)
    self.mgmt = MANAGEMENT("cpu")
    self.is_stand = False

  def reset_hand(self):
    self.mgmt.your_info["cards"] = []
    self.mgmt.your_info["A"] = 0
    self.mgmt.your_info["cards_score"] = 0
    self.current_bet = 0
  
  def decide_bet (self,base_bet:int=100):
      amount =self.chip.get_amount()
      if amount<=0:
        self.current_bet=0
        return 0
      bet_amount=min(base_bet,amount)
      self.current_bet=self.chip.bet_game(bet_amount)
      return self.current_bet

  def cpu_turn(self, deck: DRAW):
    if self.get_score() < 17:
      return "hit"
    else: 
      return "stand"

  def get_score(self) -> int:
    return self.mgmt.your_info["cards_score"]
  
def add_cpu(cpus,initial_chips:int=1000):
  if(len(cpus)>3):
    print(f"cpuの最大人数が不明です.")
    return None

  for i in range(len(cpus)):
    cpu_name = f"cpu{len(cpus)+1}"
    new_cpu = CPU(name=cpu_name,initial_chips=initial_chips)
    cpus.append(new_cpu)
  return cpus

