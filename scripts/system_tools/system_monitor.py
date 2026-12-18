#!/usr/bin/env python3
"""
System Monitor - Track CPU, RAM, and Disk usage
Part of Awesome Python Automation
"""

import psutil
import time
from datetime import datetime
import json
from pathlib import Path

class SystemMonitor:
    """Monitor system resources in real-time."""
    
    def __init__(self, log_file=None):
        self.log_file = log_file
        self.logs = []
    
    def get_cpu_usage(self):
        """Get CPU usage percentage."""
        return psutil.cpu_percent(interval=1)
    
    def get_memory_usage(self):
        """Get memory usage information."""
        memory = psutil.virtual_memory()
        return {
            'total': memory.total / (1024**3),  # GB
            'available': memory.available / (1024**3),
            'used': memory.used / (1024**3),
            'percent': memory.percent
        }
    
    def get_disk_usage(self, path='/'):
        """Get disk usage information."""
        disk = psutil.disk_usage(path)
        return {
            'total': disk.total / (1024**3),
            'used': disk.used / (1024**3),
            'free': disk.free / (1024**3),
            'percent': disk.percent
        }
    
    def get_battery_status(self):
        """Get battery status (if available)."""
        battery = psutil.sensors_battery()
        if battery:
            return {
                'percent': battery.percent,
                'power_plugged': battery.power_plugged,
                'secs_left': battery.secsleft
            }
        return None
    
    def get_network_stats(self):
        """Get network I/O statistics."""
        net = psutil.net_io_counters()
        return {
            'bytes_sent': net.bytes_sent / (1024**2),  # MB
            'bytes_recv': net.bytes_recv / (1024**2),
            'packets_sent': net.packets_sent,
            'packets_recv': net.packets_recv
        }
    
    def get_system_info(self):
        """Get comprehensive system information."""
        return {
            'timestamp': datetime.now().isoformat(),
            'cpu_percent': self.get_cpu_usage(),
            'memory': self.get_memory_usage(),
            'disk': self.get_disk_usage(),
            'battery': self.get_battery_status(),
            'network': self.get_network_stats()
        }
    
    def monitor(self, interval=5, duration=None):
        """
        Monitor system continuously.
        
        Args:
            interval: Seconds between readings
            duration: Total monitoring duration in seconds (None = infinite)
        """
        print("Starting system monitor...")
        print(f"Interval: {interval}s")
        if duration:
            print(f"Duration: {duration}s")
        print("Press Ctrl+C to stop\n")
        
        start_time = time.time()
        
        try:
            while True:
                info = self.get_system_info()
                self.logs.append(info)
                
                # Display current stats
                print(f"[{info['timestamp']}]")
                print(f"  CPU: {info['cpu_percent']:.1f}%")
                print(f"  RAM: {info['memory']['percent']:.1f}% ({info['memory']['used']:.1f}GB / {info['memory']['total']:.1f}GB)")
                print(f"  Disk: {info['disk']['percent']:.1f}% ({info['disk']['used']:.1f}GB / {info['disk']['total']:.1f}GB)")
                
                if info['battery']:
                    status = "Charging" if info['battery']['power_plugged'] else "Discharging"
                    print(f"  Battery: {info['battery']['percent']:.1f}% ({status})")
                
                print()
                
                # Check duration
                if duration and (time.time() - start_time) >= duration:
                    break
                
                time.sleep(interval)
                
        except KeyboardInterrupt:
            print("\nMonitoring stopped by user")
        
        # Save logs
        if self.log_file:
            self.save_logs()
        
        return self.logs
    
    def save_logs(self, filename=None):
        """Save monitoring logs to JSON file."""
        if filename:
            self.log_file = filename
        
        if not self.log_file:
            self.log_file = f"system_monitor_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        with open(self.log_file, 'w') as f:
            json.dump(self.logs, f, indent=2)
        
        print(f"Logs saved to {self.log_file}")
    
    def generate_report(self):
        """Generate a summary report of monitoring session."""
        if not self.logs:
            return "No monitoring data available"
        
        cpu_values = [log['cpu_percent'] for log in self.logs]
        mem_values = [log['memory']['percent'] for log in self.logs]
        disk_values = [log['disk']['percent'] for log in self.logs]
        
        report = {
            'duration_seconds': len(self.logs) * 5,  # Assuming 5s interval
            'samples': len(self.logs),
            'cpu': {
                'avg': sum(cpu_values) / len(cpu_values),
                'min': min(cpu_values),
                'max': max(cpu_values)
            },
            'memory': {
                'avg': sum(mem_values) / len(mem_values),
                'min': min(mem_values),
                'max': max(mem_values)
            },
            'disk': {
                'avg': sum(disk_values) / len(disk_values),
                'min': min(disk_values),
                'max': max(disk_values)
            }
        }
        
        return report

if __name__ == "__main__":
    import sys
    
    interval = 5
    duration = None
    log_file = None
    
    if '--interval' in sys.argv:
        idx = sys.argv.index('--interval')
        if idx + 1 < len(sys.argv):
            interval = int(sys.argv[idx + 1])
    
    if '--duration' in sys.argv:
        idx = sys.argv.index('--duration')
        if idx + 1 < len(sys.argv):
            duration = int(sys.argv[idx + 1])
    
    if '--log' in sys.argv:
        idx = sys.argv.index('--log')
        if idx + 1 < len(sys.argv):
            log_file = sys.argv[idx + 1]
    
    monitor = SystemMonitor(log_file=log_file)
    monitor.monitor(interval=interval, duration=duration)
