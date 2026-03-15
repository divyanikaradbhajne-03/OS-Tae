import os
from multiprocessing import Process

# Function that will run in the child process
def child_process():
    print("Child Process is running")
    print("Child Process ID (PID):", os.getpid())
    print("Parent Process ID (PPID):", os.getppid())

if __name__ == "__main__":

    print("Parent Process is running")
    print("Parent Process ID (PID):", os.getpid())
 # Creating child process
    p = Process(target=child_process)
 # Start child process
    p.start()
 # Wait for child process to complete
    p.join()
    print("Child Process has finished execution")