# 情報を管理

class MANAGEMENT:
  def __init__(self,type):
    self.type=type
    self.your_info={
      "your_type":{self.type},
      "cards":[],
      "A":0,
      "cards_score":0,
      "chip":{ 
        "1":0,
        "10":0,
        "100":0,
        "1000":0
        },
      "chip_score":0,
      "bet_chip":0
      }
  def add_your_chip(self,amount):
        if amount <= 0:
            print("1以上のchipを入力していません.")
            return

        self.your_info["chip_score"] += amount
        total = self.your_info["chip_score"]

        self.your_info["chip"]["1000"] = total // 1000
        total %= 1000
        self.your_info["chip"]["100"] = total // 100
        total %= 100
        self.your_info["chip"]["10"] = total // 10
        total %= 10
        self.your_info["chip"]["1"] = total

  def score_calculation(self):
    A_amount = self.your_info["A"]
    card_score=self.your_info["cards_score"]
    A_amount -= 1
    eleven_card_score = A_amount + card_score +11
    one_card_score = A_amount + card_score +1
    if eleven_card_score>21 and one_card_score >21:
      if one_card_score>eleven_card_score:
        self.your_info["card_score"]=eleven_card_score
      else:
        self.your_info["card_score"]=one_card_score
    elif eleven_card_score > one_card_score:
      self.your_info["card_score"] = eleven_card_score
    else:
      self.your_info["card_score"] = one_card_score

  def add_cards_score(self,mark,value):
    if value != 1:
      self.your_info["cards"].append((mark,value))
    else:
      self.your_info["A"]+=1
      self.your_info["cards"].append((mark,0))
    self.score_calculation()
    if self.your_info["cards_score"]>21:
      return "out"
    return "safe"

  def get_chip_and_score(self):
    chip=self.your_info["chip"]
    return chip["1"],chip["10"],chip["100"],chip["1000"],self.your_info["chip_score"]

  def get_cards_and_score(self):
    cards = self.your_info
    return cards["cards"],cards["cards_score"]

  def get_type(self):
    return self.your_info["your_type"]

  def get_A_num(self):
    return self.your_info["A"]




      

