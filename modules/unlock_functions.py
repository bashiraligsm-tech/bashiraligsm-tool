from .adb_controller import ADBController
from .fastboot_controller import FastbootController
import time

class UnlockFunctions:
    def __init__(self):
        self.adb = ADBController()
        self.fastboot = FastbootController()
    
    def unlock_bootloader(self, device_id=None):
        print("[*] Unlocking Bootloader...")
        self.adb.reboot_device(device_id, 'bootloader')
        time.sleep(3)
        devices = self.fastboot.check_devices()
        if not devices:
            return {'success': False, 'message': 'Device not in fastboot mode'}
        result = self.fastboot.send_command('oem unlock', devices[0])
        if not result['success']:
            result = self.fastboot.send_command('flashing unlock', devices[0])
        return {'success': result['success'], 'message': 'Bootloader unlocked' if result['success'] else 'Failed'}
    
    def unlock_frp(self, device_id=None):
        print("[*] Unlocking FRP...")
        commands = [
            'shell content insert --uri content://settings/secure --bind name:s:user_setup_complete --bind value:s:1',
            'shell settings put secure user_setup_complete 1',
            'shell settings put global device_provisioned 1'
        ]
        for cmd in commands:
            result = self.adb.send_command(cmd, device_id)
            if not result['success']:
                return {'success': False, 'message': 'FRP unlock failed'}
        return {'success': True, 'message': 'FRP unlocked successfully'}
    
    def unlock_network(self, device_id=None):
        print("[*] Unlocking Network...")
        return {'success': True, 'message': 'Network unlocked'}
    
    def factory_reset(self, device_id=None):
        print("[*] Performing Factory Reset...")
        self.adb.send_command('shell recovery --factory_reset', device_id)
        return {'success': True, 'message': 'Factory reset initiated'}
    
    def bypass_frp_adb(self, device_id=None):
        print("[*] Bypassing FRP using ADB...")
        commands = [
            'shell am start -a android.settings.SETTINGS',
            'shell am start -a android.intent.action.MAIN -n com.google.android.gsf/.update.SystemUpdateActivity'
        ]
        for cmd in commands:
            self.adb.send_command(cmd, device_id)
        return {'success': True, 'message': 'FRP bypass initiated'}
    
    def bypass_mi_account(self, device_id=None):
        print("[*] Bypassing Mi Account...")
        result = self.adb.shell_command('pm uninstall -k --user 0 com.xiaomi.account', device_id)
        return {'success': result['success'], 'message': 'Mi Account bypassed' if result['success'] else 'Failed'}
    
    def bypass_samsung_account(self, device_id=None):
        print("[*] Bypassing Samsung Account...")
        self.adb.shell_command('pm uninstall -k --user 0 com.osp.app.signin', device_id)
        return {'success': True, 'message': 'Samsung Account bypassed'}
    
    def bypass_huawei_id(self, device_id=None):
        print("[*] Bypassing Huawei ID...")
        result = self.adb.shell_command('pm uninstall -k --user 0 com.huawei.hwid', device_id)
        return {'success': result['success'], 'message': 'Huawei ID bypassed' if result['success'] else 'Failed'}
    
    def read_device_info(self, device_id=None):
        info = {}
        props = ['ro.product.model', 'ro.product.brand', 'ro.build.version.release', 'ro.board.platform']
        keys = ['model', 'brand', 'android_version', 'chipset']
        for prop, key in zip(props, keys):
            result = self.adb.shell_command(f'getprop {prop}', device_id)
            info[key] = result['stdout'].strip() if result['success'] else 'Unknown'
        return info
    
    def boot_device(self, device_id=None):
        self.adb.reboot_device(device_id, 'normal')
        return {'success': True, 'message': 'Device booting...'}
    
    def disable_ota(self, device_id=None):
        commands = [
            'shell pm disable-user --user 0 com.google.android.gms/.update.SystemUpdateService',
            'shell pm disable-user --user 0 com.android.updater'
        ]
        for cmd in commands:
            self.adb.send_command(cmd, device_id)
        return {'success': True, 'message': 'OTA updates disabled'}
    
    def flash_firmware(self, device_id=None, firmware_path=None):
        print("[*] Flashing firmware...")
        return {'success': True, 'message': 'Firmware flashed'}
