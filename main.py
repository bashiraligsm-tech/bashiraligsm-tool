#!/usr/bin/env python3

import sys
import time
import threading
from ui.terminal_ui import TerminalUI
from modules.device_manager import DeviceManager
from modules.unlock_functions import UnlockFunctions
from config.settings import DATABASE_PATH

class BashiraliGSMTool:
    def __init__(self):
        self.ui = TerminalUI()
        self.device_manager = DeviceManager(DATABASE_PATH)
        self.unlocker = UnlockFunctions()
        self.running = True
        self.current_device = None
        
    def check_connection(self):
        adb_devices = self.device_manager.check_adb_devices()
        fastboot_devices = self.device_manager.check_fastboot_devices()
        
        if adb_devices:
            self.current_device = adb_devices[0]
            device_info = self.device_manager.get_device_info(self.current_device)
            return "connected", device_info
        elif fastboot_devices:
            self.current_device = fastboot_devices[0]
            return "fastboot", {"device_id": self.current_device}
        else:
            self.current_device = None
            return "disconnected", None
    
    def execute_operation(self, operation):
        status, info = self.check_connection()
        
        if status == "disconnected" and operation not in ['13', '0']:
            self.ui.print_log("No device connected!", "error")
            return
        
        def show_progress():
            for i in range(101):
                if not self.running:
                    break
                self.ui.print_progress(i, 100, f"Executing")
                time.sleep(0.02)
        
        progress_thread = threading.Thread(target=show_progress)
        progress_thread.start()
        
        result = None
        if operation == "1":
            result = self.unlocker.unlock_bootloader(self.current_device)
        elif operation == "2":
            result = self.unlocker.unlock_frp(self.current_device)
        elif operation == "3":
            result = self.unlocker.unlock_network(self.current_device)
        elif operation == "4":
            result = self.unlocker.factory_reset(self.current_device)
        elif operation == "5":
            result = self.unlocker.bypass_frp_adb(self.current_device)
        elif operation == "6":
            result = self.unlocker.bypass_mi_account(self.current_device)
        elif operation == "7":
            result = self.unlocker.bypass_samsung_account(self.current_device)
        elif operation == "8":
            result = self.unlocker.bypass_huawei_id(self.current_device)
        elif operation == "9":
            result = self.unlocker.flash_firmware(self.current_device)
        elif operation == "10":
            info = self.unlocker.read_device_info(self.current_device)
            self.ui.print_log(f"Device: {info.get('brand', 'Unknown')} {info.get('model', 'Unknown')}")
            self.ui.print_log(f"Android: {info.get('android_version', 'Unknown')}")
            self.ui.print_log(f"Chipset: {info.get('chipset', 'Unknown')}")
            result = {'success': True}
        elif operation == "11":
            result = self.unlocker.boot_device(self.current_device)
        elif operation == "12":
            result = self.unlocker.disable_ota(self.current_device)
        
        time.sleep(2)
        
        if result and result.get('success'):
            self.ui.print_log(result.get('message', 'Operation completed!'), "success")
        elif result:
            self.ui.print_log(result.get('message', 'Operation failed'), "error")
    
    def run(self):
        while self.running:
            self.ui.clear_screen()
            self.ui.print_header()
            self.ui.print_brands()
            
            status, info = self.check_connection()
            if status == "connected":
                self.ui.print_status("connected", f"{info.get('brand', 'Device')} {info.get('model', '')} - Android {info.get('android_version', '')}")
            else:
                self.ui.print_status("disconnected", "Waiting for device...")
            
            self.ui.print_menu()
            self.ui.print_footer()
            
            choice = self.ui.get_user_input()
            
            if choice == "0":
                self.running = False
                self.ui.print_log("Exiting tool... Goodbye!", "success")
                break
            elif choice == "13":
                continue
            elif choice in ["1","2","3","4","5","6","7","8","9","10","11","12"]:
                self.execute_operation(choice)
                input("\nPress Enter to continue...")
            else:
                self.ui.print_log("Invalid option!", "error")
                time.sleep(1)

if __name__ == "__main__":
    try:
        tool = BashiraliGSMTool()
        tool.run()
    except KeyboardInterrupt:
        print("\n\n[!] Tool stopped")
    except Exception as e:
        print(f"\n[!] Error: {e}")
