import os
import shutil
import subprocess
import json

WORKSPACE = "/home/bingle/Downloads/skillmoment"
TARGET_DIR = os.path.join(WORKSPACE, "dummyimages")
BACKUP_DIR = os.path.join(WORKSPACE, ".media-backup")
STATE_FILE = os.path.join(WORKSPACE, ".agents", "media-compressor-state.json")

def main():
    if not os.path.exists(BACKUP_DIR):
        os.makedirs(BACKUP_DIR)
    
    # Ensure state directory exists
    state_dir = os.path.dirname(STATE_FILE)
    if not os.path.exists(state_dir):
        os.makedirs(state_dir)
        
    results = []
    
    files = [f for f in os.listdir(TARGET_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp', '.gif'))]
    
    for filename in files:
        filepath = os.path.join(TARGET_DIR, filename)
        backup_path = os.path.join(BACKUP_DIR, filename)
        
        # Save original size
        orig_size = os.path.getsize(filepath)
        
        # Backup file
        shutil.copy2(filepath, backup_path)
        
        # Compress in-place using ffmpeg
        temp_out = filepath + ".tmp.png"
        try:
            # Using mixing prediction and 8-bit palette format for maximum PNG compression
            cmd = ["ffmpeg", "-i", backup_path, "-pred", "mixed", "-pix_fmt", "pal8", "-y", temp_out]
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
            if os.path.exists(temp_out) and os.path.getsize(temp_out) < orig_size:
                shutil.move(temp_out, filepath)
            else:
                if os.path.exists(temp_out):
                    os.remove(temp_out)
        except Exception as e:
            if os.path.exists(temp_out):
                os.remove(temp_out)
            print(f"Error compressing {filename}: {e}")
            
        new_size = os.path.getsize(filepath)
        savings = ((orig_size - new_size) / orig_size) * 100
        
        results.append({
            "path": os.path.relpath(filepath, WORKSPACE),
            "originalSize": orig_size,
            "newSize": new_size,
            "savings": round(savings, 2)
        })
        
    # Sort by original size descending
    results.sort(key=lambda x: x["originalSize"], reverse=True)
    
    # Write state file
    state_data = {
        "currentIndex": len(results),
        "results": results
    }
    with open(STATE_FILE, "w") as f:
        json.dump(state_data, f, indent=2)
        
    # Print results table
    print("| File Path | Original Size | Compressed Size | Savings (%) |")
    print("| --- | --- | --- | --- |")
    for r in results[:20]:
        print(f"| {r['path']} | {r['originalSize']} | {r['newSize']} | {r['savings']}% |")

if __name__ == "__main__":
    main()
