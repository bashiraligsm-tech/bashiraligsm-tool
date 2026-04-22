import subprocess

class FastbootController:
    def __init__(self):
        pass
    
    def check_devices(self):
        try:
            result = subprocess.run(['fastboot', 'devices'], capture_output=True, text=True)
            devices = []
            for line in result.stdout.strip().split('\n'):
                if line.strip():
                    devices.append(line.split('\t')[0])
            return devices
        except Exception:
            return []
    
    def send_command(self, command, device_id=None):
        try:
            if device_id:
                full_cmd = ['fastboot', '-s', device_id] + command.split()
            else:
                full_cmd = ['fastboot'] + command.split()
            
            result = subprocess.run(full_cmd, capture_output=True, text=True, timeout=30)
            return {
                'success': result.returncode == 0,
                'stdout': result.stdout,
                'stderr': result.stderr
            }
        except Exception as e:
            return {'success': False, 'stdout': '', 'stderr': str(e)}
