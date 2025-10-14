#!/usr/bin/env python3
"""
Script to run all Spark streaming jobs simultaneously with proper Java configuration
"""

import subprocess
import sys
import os
import signal
import time

# Global list to keep track of subprocesses
processes = []

def signal_handler(sig, frame):
    """Handle Ctrl+C gracefully"""
    print("\nStopping all Spark jobs...")
    for process in processes:
        try:
            process.terminate()
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
    print("All Spark jobs stopped.")
    sys.exit(0)

def run_job(script_name, job_name):
    """Run a Spark job in a subprocess"""
    try:
        # Set environment variables for Java compatibility
        env = os.environ.copy()
        env['JAVA_HOME'] = r'C:\Program Files\Java\jdk-14.0.2'
        env['PATH'] = env['JAVA_HOME'] + r'\bin;' + env['PATH']
        env['SPARK_SUBMIT_OPTS'] = (
            "--add-opens java.base/java.lang=ALL-UNNAMED "
            "--add-opens java.base/java.lang.invoke=ALL-UNNAMED "
            "--add-opens java.base/java.lang.reflect=ALL-UNNAMED "
            "--add-opens java.base/java.io=ALL-UNNAMED "
            "--add-opens java.base/java.net=ALL-UNNAMED "
            "--add-opens java.base/java.nio=ALL-UNNAMED "
            "--add-opens java.base/java.util=ALL-UNNAMED "
            "--add-opens java.base/java.util.concurrent=ALL-UNNAMED "
            "--add-opens java.base/java.util.concurrent.atomic=ALL-UNNAMED "
            "--add-opens java.base/sun.nio.ch=ALL-UNNAMED "
            "--add-opens java.base/sun.nio.cs=ALL-UNNAMED "
            "--add-opens java.base/sun.security.action=ALL-UNNAMED "
            "--add-opens java.base/sun.util.calendar=ALL-UNNAMED "
            "--add-opens java.security.jgss/sun.security.krb5=ALL-UNNAMED"
        )
        
        # Start the process
        process = subprocess.Popen(
            [sys.executable, script_name],
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
            universal_newlines=True
        )
        
        processes.append(process)
        print(f"Started {job_name} (PID: {process.pid})")
        return process
        
    except Exception as e:
        print(f"Error starting {job_name}: {str(e)}")
        return None

def monitor_processes():
    """Monitor all processes and print their output"""
    while True:
        for i, process in enumerate(processes):
            if process.poll() is not None:  # Process has finished
                stdout, stderr = process.communicate()
                if stdout:
                    print(f"Process {i} stdout: {stdout}")
                if stderr:
                    print(f"Process {i} stderr: {stderr}")
                print(f"Process {i} finished with return code {process.returncode}")
        
        # Check if all processes are done
        if all(process.poll() is not None for process in processes):
            break
            
        time.sleep(1)

def main():
    """Main function to run all Spark jobs"""
    # Set up signal handler for Ctrl+C
    signal.signal(signal.SIGINT, signal_handler)
    
    print("=" * 60)
    print("Starting all Spark Streaming Jobs")
    print("=" * 60)
    print("Press Ctrl+C to stop all jobs")
    print()
    
    # List of jobs to run
    jobs = [
        ("consume_inventory_stream.py", "Inventory Stream Processor"),
        ("consume_sales_stream.py", "Sales Stream Processor"),
        ("consume_iot_stream.py", "IoT Stream Processor"),
        ("consume_delivery_stream.py", "Delivery Stream Processor")
    ]
    
    # Start all jobs
    started_processes = []
    for script_name, job_name in jobs:
        if os.path.exists(script_name):
            process = run_job(script_name, job_name)
            if process:
                started_processes.append((process, job_name))
        else:
            print(f"Warning: {script_name} not found")
    
    if not started_processes:
        print("No jobs were started. Check if the script files exist.")
        return
    
    print(f"\nStarted {len(started_processes)} Spark jobs.")
    print("Jobs are now running in the background.")
    print("Check individual job outputs for details.")
    print("\nWaiting for jobs... (Press Ctrl+C to stop)")
    
    try:
        # Wait for all processes to complete (they won't in streaming jobs)
        for process, job_name in started_processes:
            process.wait()
    except KeyboardInterrupt:
        signal_handler(signal.SIGINT, None)

if __name__ == "__main__":
    main()