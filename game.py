import random as r
from deck import DRAW
from player import PLAYER
from dealer import DEALER
from chip import CHIP


MAX_CPUS = 4


class GAME:

    def __init__(self, player_name: str = "player_01", max_rounds: int = 5):
        self.player_name = player_name
        self.max_rounds = max_rounds
        self.current_round = 0
        self.deck = DRAW(2)
        
        self.dealer = DEALER()
        self.player = PLAYER(self.player_name)

    def bet(self, player_bet_amount: int,unit : str):
        """プレイヤーがチップを賭ける"""
        self.player.mgmt.your_info["chip"][unit] -=player_bet_amount
        self.player.mgmt.your_info["bet_chip"] += int(unit) * player_bet_amount 

    def settle_round(self):
        """ディーラーとplayerのスコアを比較して勝敗判定とチップ精算を行う"""
        dealer_score = self.dealer.mgmt.your_info["cards_score"]
        score = self.player.mgmt.your_info["cards_score"]
        bust = score > 21

        if bust:
            outcome = "lose"
        elif dealer_score > 21 or score > dealer_score:
            outcome = "win"
        elif score < dealer_score:
            outcome = "lose"
        else:
            outcome = "draw"

        bets_amount = self.player.mgmt.your_info["bet_chip"]
        current_chip = self.player.mgmt.your_info["chip_score"]
        return_money = CHIP(current_chip).return_chip(bets_amount, outcome)
        self.player.mgmt.your_info["bet_chip"] = 0
        self.player.mgmt.your_info["chip_score"] += return_money - bets_amount
        self.player.mgmt.add_your_chip(0)
        return return_money

    def next_round(self):
        """次のラウンドに向けて手札やラウンド状態をリセットする"""
        self.current_round += 1
        self.player.mgmt.your_info["cards"] = []
        self.player.mgmt.your_info["A"] = 0
        self.player.mgmt.your_info["cards_score"] = 0
        self.dealer.mgmt.your_info["cards"] = []
        self.dealer.mgmt.your_info["A"] = 0
        self.dealer.mgmt.your_info["cards_score"] = 0

    def is_game_over(self):
        """規定ラウンドに達したか,playerのチップがなくなったか判定"""
        round = self.current_round <= self.max_rounds
        chip  = self.player.mgmt.your_info["chip_score"] <=0
        if chip:
          if round:
            return True
        
        return False