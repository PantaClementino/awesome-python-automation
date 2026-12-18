#!/usr/bin/env python3
"""
Process Manager - Manage running processes
Part of Awesome Python Automation
"""

import psutil
import time
from datetime import datetime

class ProcessManager:
    """Manage and monitor running processes."""
    
    def __init__(self):
        self.processes = []
    
    def list_processes(self, sort_by='cpu'):
        """List all running processes."""
        self.processes = []
        
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent', 'status']):
            try:
                self.processes.append(proc.info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        
        # Sort processes
        if sort_by == 'cpu':
            self.processes.sort(key=lambda x: x.get('cpu_percent', 0), reverse=True)
        elif sort_by == 'memory':
            self.processes.sort(key=lambda x: x.get('memory_percent', 0), reverse=True)
        elif sort_by == 'name':
            self.processes.sort(key=lambda x: x.get('name', ''))
        
        return self.processes
    
    def display_processes(self, limit=20):
        """Display top processes."""
        print(f"\nTop {limit} processes:")
        print(f"{'PID':<8} {'Name':<25} {'CPU%':<8} {'MEM%':<8} {'Status':<10}")
        print("-" * 60)
        
        for proc in self.processes[:limit]:
            pid = proc.get('pid', 'N/A')
            name = proc.get('name', 'N/A')[:24]
            cpu = proc.get('cpu_percent', 0)
            mem = proc.get('memory_percent', 0)
            status = proc.get('status', 'N/A')
            
            print(f"{pid:<8} {name:<25} {cpu:>6.1f}% {mem:>6.1f}% {status:<10}")
    
    def find_process(self, name_pattern):
        """Find processes by name pattern."""
        import re
        pattern = re.compile(name_pattern, re.IGNORECASE)
        
        found = []
        for proc in self.processes:
            if pattern.search(proc.get('name', '')):
                found.append(proc)
        
        print(f"Found {len(found)} processes matching '{name_pattern}'")
        return found
    
    def kill_process(self, pid):
        """Kill a process by PID."""
        try:
            proc = psutil.Process(pid)
            proc.terminate()
            proc.wait(timeout=5)
            print(f"✓ Process {pid} terminated")
            return True
        except psutil.NoSuchProcess:
            print(f"✗ Process {pid} not found")
            return False
        except psutil.TimeoutExpired:
            print(f"✗ Process {pid} did not terminate, forcing kill")
            proc.kill()
            return True
        except Exception as e:
            print(f"✗ Error killing process {pid}: {e}")
            return False
    
    def monitor_process(self, pid, interval=5, duration=None):
        """Monitor a specific process."""
        print(f"Monitoring process {pid}...")
        print("Press Ctrl+C to stop\n")
        
        start_time = time.time()
        
        try:
            proc = psutil.Process(pid)
            
            while True:
                cpu = proc.cpu_percent(interval=1)
                mem = proc.memory_percent()
                status = proc.status()
                
                timestamp = datetime.now().strftime('%H:%M:%S')
                print(f"[{timestamp}] PID: {pid} | CPU: {cpu:.1f}% | MEM: {mem:.1f}% | Status: {status}")
                
                if duration and (time.time() - start_time) >= duration:
                    break
                
                time.sleep(interval)
                
        except psutil.NoSuchProcess:
            print(f"Process {pid} no longer exists")
        except KeyboardInterrupt:
            print("\nMonitoring stopped")
    
    def get_system_summary(self):
        """Get a summary of system processes."""
        total_processes = len(self.processes)
        
        # Count by status
        status_counts = {}
        for proc in self.processes:
            status = proc.get('status', 'unknown')
            status_counts[status] = status_counts.get(status, 0) + 1
        
        # Total resource usage
        total_cpu = sum(proc.get('cpu_percent', 0) for proc in self.processes)
        total_mem = sum(proc.get('memory_percent', 0) for proc in self.processes)
        
        summary = {
            'total_processes': total_processes,
            'status_counts': status_counts,
            'total_cpu': total_cpu,
            'total_memory': total_mem
        }
        
        print(f"\nSystem Summary:")
        print(f"  Total processes: {total_processes}")
        print(f"  Total CPU usage: {total_cpu:.1f}%")
        print(f"  Total memory usage: {total_mem:.1f}%")
        print(f"\nProcess status breakdown:")
        for status, count in sorted(status_counts.items()):
            print(f"  {status}: {count}")
        
        return summary

if __name__ == "__main__":
    import sys
    
    manager = ProcessManager()
    manager.list_processes()
    manager.display_processes(limit=20)
    manager.get_system_summary()
