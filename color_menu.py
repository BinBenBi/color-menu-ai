# -*- coding: utf-8 -*-
from pystyle import Colors, Colorate, Write, System
import os, time, random, sys, select

System.Clear()

# -------------------------
# Hiệu ứng gõ chữ AI
# -------------------------
def typing_effect(text, color=Colors.cyan, delay=0.03):
    """Hiệu ứng gõ chữ (ASCII-safe)"""
    for char in text:
        sys.stdout.write(Colorate.Horizontal(color, char, 1))
        sys.stdout.flush()
        time.sleep(delay)
    print()

# -------------------------
# Banner chính
# -------------------------
banner = r"""
===============================================
           PYSTYLE COLOR MENU DEMO
===============================================
 Chon che do mau de hien thi chu:
  [1] Do -> Vang
  [2] Xanh duong -> Xanh la
  [3] Do -> Xanh duong
  [4] Trang -> Den
  [5] Matrix Hacker Mode
  [6] Rainbow Auto Mode
  [0] Thoat
===============================================
"""

# -------------------------
# Hiển thị banner menu
# -------------------------
def hien_thi_banner():
    System.Clear()
    typing_effect("Dang khoi dong menu...", Colors.blue_to_green, 0.02)
    time.sleep(0.5)
    print(Colorate.Horizontal(Colors.red_to_yellow, banner, 1))

# -------------------------
# Hiển thị chế độ màu
# -------------------------
def hien_thi_mau(kieu):
    System.Clear()
    text = "Hieu ung mau dang hoat dong voi PYSTYLE"
    if kieu == '1':
        print(Colorate.Horizontal(Colors.red_to_yellow, text, 1))
    elif kieu == '2':
        print(Colorate.Horizontal(Colors.blue_to_green, text, 1))
    elif kieu == '3':
        print(Colorate.Horizontal(Colors.red_to_blue, text, 1))
    elif kieu == '4':
        print(Colorate.Vertical(Colors.white_to_black, text, 1))
    elif kieu == '5':
        matrix_hacker_mode()
        return
    elif kieu == '6':
        rainbow_auto_mode()
        return
    else:
        print("Lua chon khong hop le!")
    print()
    Write.Input("Nhan Enter de quay lai menu...", Colors.white)

# -------------------------
# MATRIX HACKER MODE (có phím Q thoát)
# -------------------------
def matrix_hacker_mode():
    System.Clear()
    print(Colorate.Horizontal(Colors.green_to_black, "MATRIX HACKER MODE dang hoat dong... (Nhan 'Q' hoac Ctrl+C de thoat)\n", 1))
    chuoi = "01ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    try:
        while True:
            dong = "".join(random.choice(chuoi) for _ in range(80))
            print(Colorate.Vertical(Colors.green_to_black, dong))
            time.sleep(0.05)

            # Kiểm tra phím Q để thoát
            if sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
                key = sys.stdin.read(1).lower()
                if key == 'q':
                    break
    except KeyboardInterrupt:
        pass
    Write.Input("\nNhan Enter de quay lai menu...", Colors.white)

# -------------------------
# RAINBOW MODE (tự đổi màu)
# -------------------------
def rainbow_auto_mode():
    System.Clear()
    print(Colorate.Horizontal(Colors.red_to_blue, "RAINBOW AUTO MODE dang hoat dong... (Nhan Ctrl+C de thoat)\n", 1))
    text = "PYSTYLE AUTO RAINBOW COLOR MODE ACTIVE"
    try:
        while True:
            print(Colorate.Horizontal(random.choice([
                Colors.red_to_yellow,
                Colors.blue_to_green,
                Colors.red_to_blue,
                Colors.purple_to_red
            ]), text, 1))
            time.sleep(0.2)
    except KeyboardInterrupt:
        pass
    Write.Input("\nNhan Enter de quay lai menu...", Colors.white)

# -------------------------
# Vòng lặp chính
# -------------------------
while True:
    hien_thi_banner()
    chon = Write.Input("Nhap lua chon (0-6): ", Colors.cyan, interval=0.03)

    if chon == '0':
        System.Clear()
        typing_effect("Dang thoat chuong trinh...", Colors.blue_to_green, 0.02)
        print(Colorate.Horizontal(Colors.blue_to_green, "Tam biet!", 1))
        break
    else:
        hien_thi_mau(chon)
        time.sleep(0.5)
