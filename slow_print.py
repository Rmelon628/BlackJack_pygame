#文字の表示の見た目の変更
import time
def slow_print(self,texts,delay):
  for text in texts:
    print(text,end='',flush=True) # flush=Trueで即時出力
    time.sleep(delay) # 指定した秒数待つ
  print() #改行