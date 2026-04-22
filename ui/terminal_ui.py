import os
import time
from prettytable import PrettyTable

class TerminalUI:
    def __init__(self):
        pass
        
    def clear_screen(self):
        os.system('clear')
    
    def print_header(self):
        print("\033[91m" + "=" * 50)
        print("\033[91m" + " " * 10 + "BASHIRALI GSM UNLOCK TOOL")
        print("\033[93m" + " " * 8 + "THE MASTER KEY TO YOUR DIGITAL ACCESS")
        print("\033[94m" + "=" * 50 + "\033[0m")
        print()
    
    def print_brands(self):
        brands = ['SAMSUNG', 'XIAOMI', 'HUAWEI', 'OPPO', 'VIVO', 'REALME', 
                  'TECNO', 'INFINIX', 'NOKIA', 'APPLE', 'MEDIATEK']
        row = ""
        for i, brand in enumerate(brands):
            color = '\033[92m' if i % 2 == 0 else '\033[96m'
            row += color + f" {brand:10} "
        print(row + '\033[0m')
        print()
    
    def print_status(self, status, message):
        if status == "connected":
            print("\033[92m✓ CONNECTED\033[0m - " + message)
        else:
            print("\033[91m✗ NOT CONNECTED\033[0m - " + message)
        print()
    
    def print_menu(self):
        table = PrettyTable()
        table.field_names = ["#", "CATEGORY", "FUNCTION"]
        table.align = "L"
        
        menu = [
            ["1", "UNLOCK", "Unlock Bootloader"],
            ["2", "UNLOCK", "Unlock FRP"],
            ["3", "UNLOCK", "Unlock Network"],
            ["4", "UNLOCK", "Factory Reset"],
            ["5", "BYPASS", "Bypass FRP (ADB)"],
            ["6", "BYPASS", "Bypass Mi Account"],
            ["7", "BYPASS", "Bypass Samsung Account"],
            ["8", "BYPASS", "Bypass Huawei ID"],
            ["9", "FLASH", "Flash Firmware"],
            ["10", "TOOLS", "Read Device Info"],
            ["11", "TOOLS", "Boot Device"],
            ["12", "TOOLS", "Disable OTA Update"],
            ["13", "SYSTEM", "Clear Logs"],
            ["0", "SYSTEM", "Exit Tool"]
        ]
        
        for item in menu:
            table.add_row(item)
        
        print(table)
        print()
    
    def print_log(self, message, log_type="info"):
        timestamp = time.strftime("%H:%M:%S")
        if log_type == "success":
            print(f"\033[92m[{timestamp}] ✓ {message}\033[0m")
        elif log_type == "error":
            print(f"\033[91m[{timestamp}] ✗ {message}\033[0m")
        elif log_type == "warning":
            print(f"\033[93m[{timestamp}] ⚠ {message}\033[0m")
        else:
            print(f"\033[96m[{timestamp}] → {message}\033[0m")
    
    def print_progress(self, current, total, operation="Processing"):
        percent = (current / total) * 100
        bar_length = 30
        filled = int(bar_length * current // total)
        bar = '█' * filled + '░' * (bar_length - filled)
        print(f"\r\033[96m{operation}: |{bar}| {percent:.1f}%\033[0m", end="")
        if current == total:
            print()
    
    def get_user_input(self):
        return input("\033[93m\n[>] Select option: \033[0m")
    
    def print_footer(self):
        print()
        print("\033[91m" + "-" * 50)
        print("\033[97mVersion: 1.0.0.0 | Last Update: 05-06-2024")
        print("\033[96mTelegram: @bashiraligsm_support")
        print("\033[96mYouTube: BashiraliGSM Official")
        print("\033[91m" + "-" * 50 + "\033[0m")
