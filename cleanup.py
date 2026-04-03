import os
def cleanup_temp_files():
    folder = "temp_files"
    if not os.path.exists(folder):
        return
    for file in os.listdir(folder):
        file_path = os.path.join(folder, file)
        try:
            os.remove(file_path)
        except:
            pass
    print("Temporary files cleaned")
