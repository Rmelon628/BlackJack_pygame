# プログラムの開始・メインループ
from game import GAME

import sys
import pygame as py
from pygame.locals import *
import random as r

homescreen = "assets/game_background.webp"
background = "assets/homescreen.webp"
STRAT_button = "assets/START_button.webp"
setting_button = "assets/setting_button.webp"
buck_button = "assets/back_button.png"

BlackJackOldMan = "assets/blackjack_oldman.webp"
quote = "assets/serihu.webp"

onechip ="assets/onechip.webp"
tenchip ="assets/tenchip.webp"
hundredchip ="assets/hundredchip.webp"
thousandchip ="assets/thousandchip.webp"

def make_setting(sc_width,sc_height,sc_center,screen,setting_text,active_input,error_message):
  blur_rect = py.Rect(sc_center[0]/2,0, sc_width // 2, sc_height)
  sub = screen.subsurface(blur_rect).copy()
  
  scale_factor = 10
  small = py.transform.smoothscale(sub,(blur_rect.width// scale_factor,blur_rect.height// scale_factor))
  blurred = py.transform.smoothscale(small,(blur_rect.width,blur_rect.height))
  
  screen.blit(blurred,blur_rect)
  py.draw.rect(screen,(0,0,0),blur_rect,2)
  
  font = py.font.SysFont("meiryo",30)
  small_font = py.font.SysFont("meiryo",20)
  
  labels = {
    "player_name":"プレイヤー名",
    "play_game":"ゲーム数"
  }
  
  input_rects = {}
  
  start_y = sc_height //4
  gap = 100
  
  for i,key in enumerate(labels):
    y = start_y + i * gap
    text = font.render(labels[key],True,(255,255,255))
    screen.blit(text,(blur_rect.x + 40,y))
    
    input_rect = py.Rect(
            blur_rect.x + 250,
            y,
            200,
            45
        )
    
    input_rects[key] = input_rect
    
    if active_input == key:
      color = (100,180,255)
    else:
      color = (255,255,255)

    py.draw.rect(screen,color,input_rect,2)
  
    value = font.render(setting_text[key],True,(255,255,255))
    
    screen.blit(
      value,
      (input_rect.x + 10,input_rect.y+5)
      )
    if error_message:
        error = small_font.render(
            error_message,
            True,
            (255, 80, 80)
        )

        screen.blit(
            error,
            (blur_rect.x + 40, sc_height * 3 // 4)
        )

  return input_rects

def handle_setting_input(event, setting_text, active_input):

    if active_input is None:
        return

    # Backspace
    if event.type == py.KEYDOWN:

        if event.key == py.K_BACKSPACE:
            setting_text[active_input] = setting_text[active_input][:-1]

    # 文字入力
    if event.type == py.TEXTINPUT:

        setting_text[active_input] += event.text
        

def handle_bet_setting_input(event, bet_amount_text, active):

    if active is None:
        return

    # Backspace
    if event.type == py.KEYDOWN:

        if event.key == py.K_BACKSPACE:
            bet_amount_text[active] = bet_amount_text[active][:-1]

    # 文字入力
    if event.type == py.TEXTINPUT:

        bet_amount_text[active] += event.text
        
def check_setting(setting_text,settings,DEFAULT_SETTING):
  error = ""

    # プレイヤー名
  name = setting_text["player_name"]

  if not 1 <= len(name) <= 12:

        setting_text["player_name"] = DEFAULT_SETTING["player_name"]

        settings["player_name"] = DEFAULT_SETTING["player_name"]

        error = "名前は1～12文字で入力してください。"

  else:
        settings["player_name"] = name

  try:
    play_game = int(setting_text["play_game"])
    if not 1 <=play_game<=5:
      raise ValueError
    
    settings["play_game"] = play_game
  except ValueError:
    setting_text["play_game"] = str(DEFAULT_SETTING["play_game"])
    settings["play_game"] = DEFAULT_SETTING["play_game"]
    
    error = "プレイ数は1プレイ以上5プレイ以下にしてください."
    
  return error
  
def player():
  pass

def dealer():
  pass

def bet(game):
  pass

def card_size(screen_width,screen_height):
  card_x = int(screen_width /16)
  card_y = int(card_x * 1.4)
  
  if(card_y >=screen_height * 3 /8):
    card_x = int (screen_height * 3 /8 -10)
    card_y = int (card_x / 1.4)
    
  card_sizes = (card_x,card_y)
  return card_sizes


def player_region(screen_width,screen_height): 
  
  player_rect = py.Rect(screen_width /4,screen_height / 8 * 5,screen_width /2,screen_height / 8 * 3)
  
  return player_rect

def dealer_region(screen_width,screen_height):
  dealer_rect = py.Rect(screen_width /4,0,screen_width /2,screen_height / 8)
  
  return dealer_rect

def dealer_quote_region(screen_width,screen_height,BlackJackOldMan,oldman_quote):
  BlackjackoldMan = py.image.load(BlackJackOldMan).convert_alpha()
  OldMan_quote = py.image.load(oldman_quote).convert_alpha()
      
  dealer_character_rect = BlackjackoldMan.get_rect(center=(screen_width /2,screen_height / 4 * 3))
  dealer_quote_rect =OldMan_quote.get_rect(center=(screen_width / 4 * 3,screen_height /  4 * 3))
  
  return dealer_character_rect,dealer_quote_rect



def bet_region(screen,screen_width,screen_height,onechip,tenchip,hundredchip,thousandchip):
  
  blur_rect = py.Rect(screen_width * 3/4,0, screen_width * 1/4,screen_height)
  sub = screen.subsurface(blur_rect).copy()
  
  scale_factor = 10
  small = py.transform.smoothscale(sub,(blur_rect.width// scale_factor,blur_rect.height// scale_factor))
  blurred = py.transform.smoothscale(small,(blur_rect.width,blur_rect.height))
  
  screen.blit(blurred,blur_rect)
  
  OneChip = py.image.load(onechip).convert_alpha()
  TenChip = py.image.load(tenchip).convert_alpha()
  HundredChip = py.image.load(hundredchip).convert_alpha()
  ThousandChip = py.image.load(thousandchip).convert_alpha()
  
  gap = 60
  
  chip_width_scale = screen_width / min(OneChip.get_width(),TenChip.get_width(),HundredChip.get_width(),HundredChip.get_height(),ThousandChip.get_width())
  chip_height_scale= screen_height / min(OneChip.get_height(),TenChip.get_height(),HundredChip.get_height(),ThousandChip.get_height())
  
  OneChip, TenChip, HundredChip, ThousandChip = [
    py.transform.smoothscale(chip, (chip_width_scale, chip_height_scale))
    for chip in (OneChip, TenChip, HundredChip, ThousandChip)
  ]
  
  HundredChip_rect = HundredChip.get_rect(center=(screen_width * 7 /8,screen_width /2 +gap))
  TenChip_rect = TenChip.get_rect(center=(screen_width * 7 /8,screen_height / 2 -gap/2))
  OneChip_rect = OneChip.get_rect(center=(screen_width * 7 /8,screen_height / 2 -(gap /2 + TenChip_rect.y)))
  ThousandChip_rect = ThousandChip.get_rect(center=(screen_width * 7 /8,screen_height /2+(gap+HundredChip_rect.y)))
  
  WHITE = (255,255,255) 
  py.draw.rect(screen,WHITE,(screen_width * 3/4,0,screen_width * 1/4,screen_height),width=2,border_radius=15)
  
  screen.blit(OneChip,OneChip_rect)
  screen.blit(TenChip,TenChip_rect)
  screen.blit(HundredChip,HundredChip_rect)
  screen.blit(ThousandChip,ThousandChip_rect)
  
  return OneChip_rect,TenChip_rect,HundredChip_rect,ThousandChip

def make_card(card_x,card_y,number,kind,screen,SCREEN_WIDTH ,SCREEN_HEIGHT): #位置と大きさとカードの種類(ハートとかスペードとか)
  card_size_x,card_size_y = card_size(SCREEN_WIDTH,SCREEN_HEIGHT)
  card_rect = py.Rect(card_x,card_y,card_size_x,card_size_y)
  
  WHITE = py.Color(255,255,255)
  BLACK = py.Color(0,0,0)
  RED = py.Color(200, 30, 30)
  
  py.draw.rect(screen,WHITE,card_rect, border_radius=8)
  py.draw.rect(screen,BLACK,card_rect,2, border_radius=8)
  
  font = py.font.SysFont(None, 35)
  
  if number =="1" or number =="A" or kind == "♥" or kind =="♦":
    number_text = font.render(number, True, RED)
    kind_text = font.render(kind, True, RED)
  else:
    number_text = font.render(number, True, BLACK)
    kind_text = font.render(kind, True, BLACK)
    
  
  screen.blit(number_text,(card_x + 8, card_y + 5))
  screen.blit(kind_text,(card_x + 8, card_y + 35)
    )

def should_put_card(your_info: str,game :GAME,region : py.Rect,screen_width,screen_height):
  CardSizeX,CardSizeY = card_size(screen_width,screen_height)
  if your_info =="player":
    number_sheets = len(game.player.mgmt.your_info["cards"])
    if number_sheets >6:
      x,y = region.topleft
      card_x = x +(number_sheets -1) * CardSizeX
      card_y = y +CardSizeY
    else:
      x,y = region.topleft
      card_x = x +(number_sheets -1) * CardSizeX
      card_y = y
      
  else: # dealer
    number_sheets = len(game.dealer.mgmt.your_info["cards"])
    if number_sheets >6:
      x,y = region.topleft
      card_x = x +(number_sheets -1) * CardSizeX
      card_y = y +CardSizeY
    else:
      x,y = region.topleft
      card_x = x +(number_sheets -1) * CardSizeX
      card_y = y
      
  return card_x,card_y


def draw_card(game : GAME,draw_player : str,screen,screen_width,screen_height):
  player_rect = player_region(screen_width,screen_height)
  dealer_rect = dealer_region(screen_width,screen_height)

  if (len(game.player.mgmt.your_info["cards"]) ==0) and (len(game.dealer.mgmt.your_info["cards"]) ==0):
    for _ in range(2):
      game.player.draw_from(game.deck)
      kind_player,number_player = game.player.mgmt.your_info["cards"][-1]
      card_player_x,card_player_y = should_put_card("player",game,player_rect,screen_height,screen_height)
      make_card(card_player_x,card_player_y,number_player,kind_player,screen,screen_width,screen_height)
      
      game.dealer.get_initial_card(game.deck)
      kind_dealer,number_dealer = game.dealer.mgmt.your_info["cards"][-1]
      card_dealer_x,card_dealer_y = should_put_card("player",game,player_rect,screen_height,screen_height)
      make_card(card_dealer_x,card_dealer_y,number_dealer,kind_dealer,screen,screen_width,screen_height)
  
    return 0

  else:
    if draw_player == "player":
      game.player.draw_from(game.deck)
      card_x,card_y = should_put_card("player",game,player_rect,screen_height,screen_height)
      kind,number = game.player.mgmt.your_info["cards"][-1]
      make_card(card_x,card_y,number,kind,screen,screen_width,screen_height)
    elif draw_player == "dealer":
      game.dealer.dealer_turn(game.deck)
      card_x,card_y = should_put_card("dealer",game,dealer_rect,screen_height,screen_height)
      kind,number = game.player.mgmt.your_info["cards"][-1]
      make_card(card_x,card_y,number,kind,screen,screen_width,screen_height)

    return 0
  

def bet_write(
    game: GAME,
    screen,
    screen_width,
    OneChip_rect: py.Rect,
    TenChip_rect: py.Rect,
    HundredChip_rect: py.Rect,
    ThousandChip_rect: py.Rect,
    active: str | None,
    error_message: str,
    content_bet_text
):
    gap = 30
    small_gap = 5

    font = py.font.SysFont("meiryo", 30)
    small_font = py.font.SysFont("meiryo", 20)

    # 決定ボタン
    bet_decide_button_rect = py.Rect(
        screen_width * 13 / 16,
        ThousandChip_rect.bottom + gap,
        100,
        30
    )
    bet_decide_text = font.render("決定",True,(0,0,0))

    py.draw.rect(screen, (0, 0, 0), bet_decide_button_rect)
    
    screen.blit(bet_decide_text,(screen_width * 13 / 16 +50,ThousandChip_rect.bottom + gap + 15))

    # チップ情報
    chip_data = [
        (OneChip_rect, "OneChip", "1", "1チップ"),
        (TenChip_rect, "tenChip", "10", "10チップ"),
        (HundredChip_rect, "HundredChip", "100", "100チップ"),
        (ThousandChip_rect, "ThousandChip", "1000", "1000チップ")
    ]

    input_rects = {}

    for rect, key, chip_name, label in chip_data:

        # 所持チップ数
        max_chip_amount = game.player.mgmt.your_info["chip"][chip_name]

        # 入力欄のRect
        block_rect = py.Rect(
            screen_width * 3 / 4 + gap,
            rect.bottom + gap,
            100,
            30
        )

        input_rects[key] = block_rect

        # アクティブな入力欄だけ色を変更
        if active == key:
            COLOR = (180, 220, 255)
        else:
            COLOR = (255, 255, 255)

        py.draw.rect(screen, COLOR, block_rect)

        # 入力した文字
        value = font.render(
            content_bet_text[key],
            True,
            (0, 0, 0)
        )

        screen.blit(
            value,
            (block_rect.x + 5, block_rect.y)
        )

        # チップの種類
        context = font.render(
            label,
            True,
            (255, 255, 255)
        )

        screen.blit(
            context,
            (block_rect.x - 100, block_rect.y)
        )

        # 所持数
        amount_text = font.render(
            str(max_chip_amount),
            True,
            (255, 255, 255)
        )

        screen.blit(
            amount_text,
            (block_rect.right + 15, block_rect.y)
        )

        slash_text = font.render(
            "/",
            True,
            (255, 255, 255)
        )

        screen.blit(
            slash_text,
            (block_rect.right + 75, block_rect.y)
        )

        # エラーメッセージ
        if error_message:
            error = small_font.render(
                error_message,
                True,
                (255, 80, 80)
            )

            screen.blit(
                error,
                (block_rect.x, block_rect.bottom + small_gap)
            )

    return input_rects, bet_decide_button_rect

      
def check_bet_content(content_bet_text,DEFAULT_content_bet,game : GAME):
  error = ""

  try:
      onechip_amount= int(content_bet_text["OneChip"])
      if not 0<=onechip_amount<=game.player.mgmt.your_info["chip"]["1"]:
        raise ValueError
      
      content_bet_text["OneChip"] = onechip_amount
  except ValueError:
      content_bet_text["OneChip"] = str(DEFAULT_content_bet["OneChip"])
      
      error = "1チップの数を現在所持している数にしてください."

  try:
      tenchip_amount= int(content_bet_text["TenChip"])
      if not 0<=tenchip_amount<=game.player.mgmt.your_info["chip"]["10"]:
        raise ValueError
      
      content_bet_text["TenChip"] = tenchip_amount
  except ValueError:
      content_bet_text["TenChip"] = str(DEFAULT_content_bet["TenChip"])
      
      error = "10チップの数を現在所持している数にしてください."

  try:
      hundredchip_amount= int(content_bet_text["HundredChip"])
      if not 0<=hundredchip_amount<=game.player.mgmt.your_info["chip"]["100"]:
        raise ValueError
      
      content_bet_text["HundredChip"] = hundredchip_amount
  except ValueError:
      content_bet_text["HundredChip"] = str(DEFAULT_content_bet["HundredChip"])
      
      error = "100チップの数を現在所持している数にしてください."

  try:
      thousandchip_amount= int(content_bet_text["ThousandChip"])
      if not 0<=thousandchip_amount<=game.player.mgmt.your_info["chip"]["1000"]:
        raise ValueError
      
      content_bet_text["ThousandChip"] = thousandchip_amount
  except ValueError:
      content_bet_text["ThousandChip"] = str(DEFAULT_content_bet["ThousandChip"])
      
      error = "1000チップの数を現在所持している数にしてください."
      
    
  return error
  
def bet_decide(game: GAME, content_bet_text, DEFAULT_content_bet):

    # 入力内容を検証
    error_message = check_bet_content(
        content_bet_text,
        DEFAULT_content_bet,
        game
    )

    # エラーがあれば終了
    if error_message:
        return False, error_message

    # チップを減らす
    chip_data = {
        "OneChip": "1",
        "TenChip": "10",
        "HundredChip": "100",
        "ThousandChip": "1000"
    }

    for key, chip_name in chip_data.items():

        amount = int(content_bet_text[key])

        game.bet(amount,chip_data[chip_name])

    return True, ""
  
def result_score_chip(game :GAME):
  game.settle_round()
  possible_next_game = game.is_game_over()
  
  if possible_next_game:
    game.next_round()
    return True
  
  return False

def dealer_quote(player_name):
  LINES_01 =[
    f"私ようこそ、{player_name}さん。",
    "私はディーラーです。",
    "今宵はこのテーブルで、貴方様の駆け引きのお相手を務めさせていただきます。",
    "カードの巡りは気まぐれなものですが、最後に微笑むのは冷静な判断力のみ……。",
    "準備はよろしいですか？",
    f"では、一緒に楽しみましょう、{player_name}さん。"
  ]
  LINES_02 = [
    f"ようこそ、{player_name}さん。",
      "私はディーラーです。",
      "長年この卓で数多の勝負を見届けてきましたが、今夜は格別な一戦になりそうですね。",
      "さあ、チップを賭けて運命のカードを引きましょう。",
    f"そして，一緒に楽しみましょう、{player_name}さん?"
  ]
  LINE_03=[
    f"ようこそ、{player_name}さん。",
    "私はディーラーです。"
    "この卓に座ったからには、運も度胸もすべて試されることになりますぞ。",
    "……もっとも、貴方様なら心配は無用でしょうがね。"
    f"では、一緒に楽しみましょう、{player_name}さん。"
  ]
  intro_quote = [LINES_01,LINES_02,LINE_03]
  intro = r.choice(intro_quote)

  main_quote =[
    "では次のゲームを開始しますぞ．",
    "初めにいくらのチップを書けますか？賭ける量を提示してくださいね．",
    "では，カードを配りますね．",
    f"{player_name}の方、カードを引きますか？引く場合，yを引かない場合はnを押してください．"
    "結果は...",
    "では私がひきますね。",
    "もう一枚引きましょうか...",
    "引き終えました．それでは結果を見ていきましょう．",
    f"私は負けました.お見事です．{player_name}さん.チップを贈答しますね.",
    f"私が勝ちました．次に期待ですぞ.{player_name}さん."
  ]
  
  result_quote = [
    f"ベットできるお金が無くなってしまいましたね．これで終了としますぞ.{player_name}さん",
    f"これで試合終了です.お見事ですぞ．次のゲームも楽しみましょう!{player_name}さん"
  ]
  
  quote =[intro,main_quote,result_quote]
  
  return quote

def dealer_quote_write(screen, player_name, dealer_quote_rect: py.Rect, order: int,suborder : int, event, state : dict):

    font = py.font.SysFont("meiryo", 25)

    # 会話データを取得
    if state["order"] != order:

        quotes = dealer_quote(player_name)

        state["order"] = order
        state["lines"] = quotes[order][suborder]
        state["line_index"] = 0
        state["char_index"] = 0
        state["last_time"] = py.time.get_ticks()
        state["finished"] = False

    # 会話終了済み
    if state["finished"]:
        return True

    current_time = py.time.get_ticks()

    # 200ミリ秒ごとに1文字表示
    if (
        state["char_index"] < len(state["lines"][state["line_index"]])
        and current_time - state["last_time"] >= 200
    ):
        state["char_index"] += 1
        state["last_time"] = current_time

    # 現在表示する文字列
    current_text = state["lines"][state["line_index"]][:state["char_index"]]

    # 描画
    py.draw.rect(screen, (255, 255, 255), dealer_quote_rect)

    text = font.render(current_text, True, (0, 0, 0))

    screen.blit(
        text,
        (dealer_quote_rect.x + 10, dealer_quote_rect.y + 10)
    )

    # すべての文字が表示されたか
    if state["char_index"] >= len(state["lines"][state["line_index"]]):

        # クリックされたら次のセリフへ
        if event is not None and event.type == py.MOUSEBUTTONDOWN:

            state["line_index"] += 1
            state["char_index"] = 0
            state["last_time"] = current_time

            # セリフがなくなった場合
            if state["line_index"] >= len(state["lines"]):
                state["finished"] = True
                return True

    return False
def bg_screen(is_started,screen):

  SCREEN_WIDTH ,SCREEN_HEIGHT = screen.get_size()

  hc = py.image.load(homescreen).convert_alpha()
  bg = py.image.load(background).convert_alpha()
  blur = py.image.load(setting_button).convert_alpha()
  start_button = py.image.load(STRAT_button).convert_alpha()

  bg_width = SCREEN_WIDTH / bg.get_width()
  bg_height = SCREEN_WIDTH / bg.get_height()

  hc_width = SCREEN_WIDTH / hc.get_width()
  hc_height = SCREEN_HEIGHT / hc.get_height()

  sb_width = SCREEN_WIDTH / (start_button.get_width() * 6)
  sb_height = SCREEN_HEIGHT / (start_button.get_height() * 6)
  
  blur_width = SCREEN_WIDTH / (blur.get_width() * 6)
  blur_height = SCREEN_HEIGHT / (blur.get_height() * 6)
  
  bg_scale = min(bg_width,bg_height)

  hc_scale = min(hc_width,hc_height)

  sb_scale = min(sb_width,sb_height)
  
  blur_scale = min(blur_width,blur_height)

  new_bg_width = int(bg.get_width() * bg_scale)
  new_bg_height = int(bg.get_height() * bg_scale)

  new_hc_width = int(hc.get_width() * hc_scale)
  new_hc_height = int(hc.get_height() * hc_scale)

  new_sb_width = int(start_button.get_width() * sb_scale)
  new_sb_height = int(start_button.get_height() * sb_scale)
  
  new_blur_width = int(blur.get_width() * blur_scale)
  new_blur_height = int(blur.get_height() * blur_scale)

  screen.fill((0, 0, 0))
  bg = py.transform.smoothscale(bg,(new_bg_width,new_bg_height))
  hc = py.transform.smoothscale(hc,(new_hc_width,new_hc_height))
  sb = py.transform.smoothscale(start_button,(new_sb_width,new_sb_height))
  blur = py.transform.smoothscale(blur,(new_blur_width,new_blur_height))

  hc_rect = hc.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
  bg_rect = bg.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
  sb_rect = sb.get_rect(center = (SCREEN_WIDTH // 2 , (5 * SCREEN_HEIGHT // 8)))
  blur_rect = blur.get_rect(center = (SCREEN_WIDTH // 2 , (7 * SCREEN_HEIGHT // 8)))
  
  current_bg = bg
  current_rect = bg_rect
  
  if is_started == True:
    current_bg = hc 
    current_rect = hc_rect
  
  return current_bg,current_rect,sb,sb_rect,blur,blur_rect


def main():
  py.init()
  py.display.set_caption("blackjack")
  clock = py.time.Clock()
  screen = py.display.set_mode((0,0),FULLSCREEN)
  SCREEN_WIDTH ,SCREEN_HEIGHT = screen.get_size()
  
  quote_state = {
    "order": None,
    "lines": [],
    "line_index": 0,
    "char_index": 0,
    "last_time": 0,
    "finished": False
  }
  
  DEFAULT_content_bet ={
    "OneChip" :0,
    "TenChip" :0,
    "HundredChip":0,
    "ThousandChip":1
   }
  
  content_bet_text= DEFAULT_content_bet.copy()
  
  DEFAULT_SETTING = {
    "player_name":"player",
    "play_game":3
  }
  
  setting = DEFAULT_SETTING.copy()
  
  setting_text = {
    "player_name":str(setting["player_name"]),
    "play_game":str(setting["play_game"])
  }
  
  active_input = None
  error_message = ""
  input_rects = {}
  

  game= GAME(setting["player_name"],setting["play_game"]) #インスタンス化
  

  
  close_img = py.image.load(buck_button).convert_alpha()
  
  close_img = py.transform.smoothscale(close_img,(SCREEN_WIDTH /16,SCREEN_WIDTH /16))
  
  close_rect = close_img.get_rect(center=(SCREEN_WIDTH * 3/4,close_img.width))
  
  is_started = False
  is_blur = False
  
  running = True
  current_bg,current_rect,sb,sb_rect,blur,blur_rect = bg_screen(is_started,screen)
  
  while running:

      # ① イベント処理
      for event in py.event.get():

          if event.type == QUIT:
              running = False

          # キーボード入力
          elif event.type == KEYDOWN:

              if event.key == K_ESCAPE:
                  running = False

              elif is_blur and (event.key == K_RETURN or active_input == None):

                  error_message = check_setting(
                      setting_text,
                      setting,
                      DEFAULT_SETTING
                  )

                  active_input = None
              elif is_blur and (event.key == K_BACKSPACE or event.key == K_DELETE):
                  error_message = check_setting(
                    setting_text,
                    setting,
                    DEFAULT_SETTING
                  )
                  
                  handle_setting_input(
                      event,
                      setting_text,
                      active_input
                  )

          # 文字入力
          elif event.type == py.TEXTINPUT and is_blur:

              handle_setting_input(
                  event,
                  setting_text,
                  active_input
              )

          # マウスクリック
          elif event.type == py.MOUSEBUTTONDOWN and event.button == 1:

              if not is_started and sb_rect.collidepoint(event.pos) and not is_blur:

                  is_started = True

                  current_bg,current_rect,sb,sb_rect,blur,blur_rect = bg_screen(
                      is_started,screen
                  )

              elif not is_blur and not is_started and blur_rect.collidepoint(event.pos):

                  is_blur = True

              elif is_blur and close_rect.collidepoint(event.pos):     
                    # 設定をチェックする
                error_message = check_setting(
                    setting_text,
                    setting,
                    DEFAULT_SETTING
                )
                
                if error_message == "":
                    is_blur = False
                    active_input = None
      
                                    
              elif is_blur:
                    
                  active_input = None
                  

                  for key,rect in input_rects.items():

                      if rect.collidepoint(event.pos):
                          active_input = key
                          break

      # ② 背景を毎フレーム描画
      screen.fill((0,0,0))
      screen.blit(current_bg,current_rect)

      # ③ 設定画面を表示
      if is_blur:

          input_rects = make_setting(
              SCREEN_WIDTH,
              SCREEN_HEIGHT,
              screen.get_rect().center,
              screen,
              setting_text,
              active_input,
              error_message
          )

          screen.blit(close_img,close_rect)

      # ④ メニュー画面のボタン
      if not is_started and not is_blur:

          screen.blit(blur,blur_rect)
          screen.blit(sb,sb_rect)

      # ⑤ 画面更新
      py.display.flip()
      clock.tick(60)

if __name__ == "__main__":
    main()