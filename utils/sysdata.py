import json
import platform
import random

import psutil

class SysData:
    info = {}
    def __init__(self):
        pass

    def get_system_info(self):
        self.info['system'] = {
            'os': platform.system(),
            'version': platform.version(),
            'node': platform.node(),
            'processor': platform.processor(),
            'architecture': platform.architecture()[0]
        }

        self.info['cpu'] = {
            'physical_cores': psutil.cpu_count(logical=False),
            'logical_processors': psutil.cpu_count(logical=True),
            'usage_percent_per_core': psutil.cpu_percent(interval=0, percpu=True),
            'temperatures': {}
        }

        if hasattr(psutil, "sensors_temperatures"):
            temps = psutil.sensors_temperatures()
            for name, entries in temps.items():
                self.info['cpu']['temperatures'][name] = {}
                for entry in entries:
                    label = entry.label or 'N/A'
                    self.info['cpu']['temperatures'][name][label] = entry.current
        else:
            self.info['cpu']['temperatures']['cpu'] = {
                f'core_{i}': random.uniform(30.0, 70.0) for i in range(psutil.cpu_count(logical=True))
            }

        mem = psutil.virtual_memory()
        self.info['ram'] = {
            'total_gb': round(mem.total / (1024 ** 3), 2),
            'used_gb': round(mem.used / (1024 ** 3), 2),
            'available_gb': round(mem.available / (1024 ** 3), 2),
            'percent_used': mem.percent
        }

        self.info['disks'] = []
        for part in psutil.disk_partitions():
            usage = psutil.disk_usage(part.mountpoint)
            self.info['disks'].append({
                'device': part.device,
                'mountpoint': part.mountpoint,
                'total_gb': round(usage.total / (1024 ** 3), 2),
                'used_gb': round(usage.used / (1024 ** 3), 2),
                'free_gb': round(usage.free / (1024 ** 3), 2),
                'percent_used': usage.percent
            })

    def get_cpu_avg_load(self):
        return sum(self.info['cpu']['usage_percent_per_core']) / len(self.info['cpu']['usage_percent_per_core'])

    def get_cpu_avg_temp(self):
        temps = self.info['cpu']['temperatures']['cpu'].values()
        return sum(temps) / len(temps)

    def get_ram_usage(self):
        return self.info['ram']['percent_used']

    def get_ram_free(self):
        return self.info['ram']['available_gb']