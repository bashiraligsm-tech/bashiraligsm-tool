import subprocess
import json

class DeviceManager:
    def __init__(self, db_path):
        self.db_path = db_path
        self.devices_db = self.load_database()
        
    def load_database(self):
        try:
            with open(self.db_path, 'r') as f:
                return json.load(f)
        except:
            return {"devices": []}
    
    def check_adb_devices(self):
        try:
            result = subprocess.run(['adb', 'devices'], capture_output=True, text=True)
            lines = result.stdout.strip().split('\n')[1:]
            devices = []
            for line in lines:
                if line.strip() and 'device' in line:
                    device_id = line.split('\t')[0]
                    devices.append(device_id)
            return devices
        except:
            return []
    
    def check_fastboot_devices(self):
        try:
            result = subprocess.run(['fastboot', 'devices'], capture_output=True, text=True)
            devices = []
            for line in result.stdout.strip().split('\n'):
                if line.strip():
                    devices.append(line.split('\t')[0])
            return devices
        except:
            return []
    
    def get_device_info(self, device_id):
        try:
            model = subprocess.run(['adb', '-s', device_id, 'shell', 'getprop', 'ro.product.model'], 
                                  capture_output=True, text=True).stdout.strip()
            android_version = subprocess.run(['adb', '-s', device_id, 'shell', 'getprop', 'ro.build.version.release'], 
                                            capture_output=True, text=True).stdout.strip()
            brand = subprocess.run(['adb', '-s', device_id, 'shell', 'getprop', 'ro.product.brand'], 
                                  capture_output=True, text=True).stdout.strip()
            return {
                'device_id': device_id,
                'brand': brand.upper(),
                'model': model,
                'android_version': android_version,
                'status': 'connected'
            }
        except:
            return None
    
    def check_compatibility(self, device_info):
        if not device_info:
            return {'compatible': False, 'message': 'Device not detected'}
        
        for device in self.devices_db['devices']:
            if device['brand'].upper() == device_info['brand'].upper():
                if device_info['android_version'] in device['android_versions']:
                    return {
                        'compatible': True,
                        'message': f"✅ Device supported!",
                        'unlock_methods': device['unlock_methods']
                    }
        
        return {'compatible': False, 'message': '⚠️ Device not in database'}
