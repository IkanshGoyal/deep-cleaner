import tkinter as tk
from tkinter import ttk
import psutil
import os
import hashlib
import send2trash

# Global variable to track temporary files size
temp_files_size = 0

# Function to scan temporary files
def scan_temp_files():
    global temp_files_size
    temp_files_size = 0
    if os.name == 'nt':  # Windows
        temp_dirs = [r'C:\Windows\Temp', os.path.expanduser(r'~\AppData\Local\Temp')]
    else:  # macOS or Linux
        temp_dirs = ['/tmp', os.path.expanduser('~/Library/Caches')]
    for dir in temp_dirs:
        if os.path.exists(dir):
            for root, _, files in os.walk(dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    try:
                        temp_files_size += os.path.getsize(file_path)
                    except (OSError, PermissionError):
                        pass  # Skip files that can't be accessed
    temp_size_label.config(text=f"Size: {temp_files_size / (1024*1024):.2f} MB")

# Function to delete temporary files
def delete_temp_files():
    if os.name == 'nt':
        temp_dirs = [r'C:\Windows\Temp', os.path.expanduser(r'~\AppData\Local\Temp')]
    else:
        temp_dirs = ['/tmp', os.path.expanduser('~/Library/Caches')]
    for dir in temp_dirs:
        if os.path.exists(dir):
            for root, _, files in os.walk(dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    try:
                        send2trash.send2trash(file_path)
                    except (OSError, PermissionError):
                        pass  # Skip files that can't be deleted
    scan_temp_files()  # Refresh size after deletion

# Function to browse for a directory to scan duplicates
def browse_dup_dir():
    dir_path = tk.filedialog.askdirectory()
    dup_dir_entry.delete(0, tk.END)
    dup_dir_entry.insert(0, dir_path)

# Function to scan for duplicate files
def scan_dup_files():
    dir_path = dup_dir_entry.get()
    if not dir_path:
        tk.messagebox.showerror("Error", "Please select a directory.")
        return
    # Clear previous results
    for i in dup_tree.get_children():
        dup_tree.delete(i)
    # Dictionary to store hash: [file_paths]
    hash_dict = {}
    for root, _, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                with open(file_path, 'rb') as f:
                    file_hash = hashlib.md5(f.read()).hexdigest()
                if file_hash in hash_dict:
                    hash_dict[file_hash].append(file_path)
                else:
                    hash_dict[file_hash] = [file_path]
            except (OSError, PermissionError, IOError):
                pass  # Skip unreadable files
    # Filter out non-duplicates
    dup_sets = {k: v for k, v in hash_dict.items() if len(v) > 1}
    # Populate Treeview with duplicate sets
    set_counter = 1
    for files in dup_sets.values():
        parent = dup_tree.insert('', 'end', text=f"Duplicate set {set_counter}", open=True)
        for file in files:
            dup_tree.insert(parent, 'end', text=file)
        set_counter += 1

# Function to delete selected duplicate files
def delete_selected_dup():
    selected_items = dup_tree.selection()
    for item in selected_items:
        if dup_tree.parent(item):  # Ensure it's a file (child), not a set (parent)
            file_path = dup_tree.item(item)['text']
            try:
                send2trash.send2trash(file_path)
                dup_tree.delete(item)
            except (OSError, PermissionError):
                pass  # Skip undeletable files

# Function to update storage information
def update_storage_info():
    if os.name == 'nt':
        drive = 'C:\\'
    else:
        drive = '/'
    try:
        disk = psutil.disk_usage(drive)
        total = disk.total / (1024**3)  # Convert to GB
        used = disk.used / (1024**3)
        free = disk.free / (1024**3)
        total_label.config(text=f"Total: {total:.2f} GB")
        used_label.config(text=f"Used: {used:.2f} GB")
        free_label.config(text=f"Free: {free:.2f} GB")
    except Exception as e:
        total_label.config(text=f"Error: {str(e)}")
    storage_frame.after(5000, update_storage_info)  # Update every 5 seconds

# Function to update memory information
def update_memory_info():
    try:
        mem = psutil.virtual_memory()
        total = mem.total / (1024**3)  # Convert to GB
        used = mem.used / (1024**3)
        free = mem.free / (1024**3)
        mem_total_label.config(text=f"Total: {total:.2f} GB")
        mem_used_label.config(text=f"Used: {used:.2f} GB")
        mem_free_label.config(text=f"Free: {free:.2f} GB")
    except Exception as e:
        mem_total_label.config(text=f"Error: {str(e)}")
        return

    # Update top processes
    for i in mem_tree.get_children():
        mem_tree.delete(i)
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'memory_info']):
        try:
            mem_info = proc.info['memory_info']
            if mem_info is not None:  # Check if memory_info is available
                mem_usage = mem_info.rss / (1024*1024)  # Convert to MB
                processes.append((proc.info['pid'], proc.info['name'], mem_usage))
        except (psutil.NoSuchProcess, psutil.AccessDenied, AttributeError):
            pass  # Skip processes that can't be accessed or have no memory info
    processes.sort(key=lambda x: x[2], reverse=True)
    for proc in processes[:5]:
        mem_tree.insert('', 'end', values=proc)
    memory_frame.after(5000, update_memory_info)  # Update every 5 seconds

# GUI Setup
root = tk.Tk()
root.title("Smart System Cleaner")

# Notebook for tabs
notebook = ttk.Notebook(root)
notebook.pack(fill='both', expand=True)

# Cleanup Tab
cleanup_frame = ttk.Frame(notebook)
notebook.add(cleanup_frame, text='Cleanup')

# Temporary Files Section
ttk.Label(cleanup_frame, text="Temporary Files:").grid(row=0, column=0, sticky='w', padx=5, pady=5)
temp_size_label = ttk.Label(cleanup_frame, text="Size: 0 MB")
temp_size_label.grid(row=0, column=1, padx=5, pady=5)
ttk.Button(cleanup_frame, text="Scan", command=scan_temp_files).grid(row=0, column=2, padx=5, pady=5)
ttk.Button(cleanup_frame, text="Delete", command=delete_temp_files).grid(row=0, column=3, padx=5, pady=5)

# Duplicate Files Section
ttk.Label(cleanup_frame, text="Duplicate Files:").grid(row=1, column=0, sticky='w', padx=5, pady=5)
dup_dir_entry = ttk.Entry(cleanup_frame, width=50)
dup_dir_entry.grid(row=1, column=1, columnspan=2, padx=5, pady=5)
ttk.Button(cleanup_frame, text="Browse", command=browse_dup_dir).grid(row=1, column=3, padx=5, pady=5)
ttk.Button(cleanup_frame, text="Scan", command=scan_dup_files).grid(row=2, column=0, padx=5, pady=5)
dup_tree = ttk.Treeview(cleanup_frame, columns=(), selectmode='extended', height=10)
dup_tree.grid(row=3, column=0, columnspan=3, padx=5, pady=5)
dup_tree.heading('#0', text='Duplicate Files')
ttk.Button(cleanup_frame, text="Delete Selected", command=delete_selected_dup).grid(row=3, column=3, padx=5, pady=5)

# Storage Tab
storage_frame = ttk.Frame(notebook)
notebook.add(storage_frame, text='Storage')
total_label = ttk.Label(storage_frame, text="Total: ")
total_label.grid(row=0, column=0, padx=5, pady=5)
used_label = ttk.Label(storage_frame, text="Used: ")
used_label.grid(row=1, column=0, padx=5, pady=5)
free_label = ttk.Label(storage_frame, text="Free: ")
free_label.grid(row=2, column=0, padx=5, pady=5)
update_storage_info()  # Start updates

# Memory Tab
memory_frame = ttk.Frame(notebook)
notebook.add(memory_frame, text='Memory')
mem_total_label = ttk.Label(memory_frame, text="Total: ")
mem_total_label.grid(row=0, column=0, padx=5, pady=5)
mem_used_label = ttk.Label(memory_frame, text="Used: ")
mem_used_label.grid(row=1, column=0, padx=5, pady=5)
mem_free_label = ttk.Label(memory_frame, text="Free: ")
mem_free_label.grid(row=2, column=0, padx=5, pady=5)
mem_tree = ttk.Treeview(memory_frame, columns=('PID', 'Name', 'Memory'), show='headings', height=5)
mem_tree.grid(row=3, column=0, columnspan=2, padx=5, pady=5)
mem_tree.heading('PID', text='PID')
mem_tree.heading('Name', text='Name')
mem_tree.heading('Memory', text='Memory (MB)')
update_memory_info()  # Start updates

# Start the application
root.mainloop()