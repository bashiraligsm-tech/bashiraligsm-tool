import subprocess
import time

class ADBController:
    def __init__(self):
        pass
        
    def send_command(self, command, device_id=None):
        try:
            if device_id:
                full_cmd = ['adb', '-s', device_id] + command.split()
            else:
                full_cmd = ['adb'] + command.split()
            
            result = subprocess.run(full_cmd, capture_output=True, text=True, timeout=30)
            return {
                'success': result.returncode == 0,
                'stdout': result.stdout,
                'stderr': result.stderr
            }
        except subprocess.TimeoutExpired:
            return {'success': False, 'stdout': '', 'stderr': 'Command timeout'}
        except Exception as e:
            return {'success': False, 'stdout': '', 'stderr': str(e)}
    
    def reboot_device(self, device_id=None, mode='normal'):
        modes = {
            'normal': 'reboot',
            'bootloader': 'reboot bootloader',
            'recovery': 'reboot recovery',
            'edl': 'reboot edl'
        }
        return self.send_command(modes.get(mode, 'reboot'), device_id)
    
    def enable_usb_debugging(self, device_id=None):
        commands = [
            'shell settings put global development_settings_enabled 1',
            'shell settings put global adb_enabled 1'
        ]
        results = []
        for cmd in commands:
            results.append(self.send_command(cmd, device_id))
        return all(r['success'] for r in results)
    
    def shell_command(self, command, device_id=None):
        return self.send_command(f'shell {command}', device_id)
