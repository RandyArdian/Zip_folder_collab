import os
import zipfile

def zip_folder(folder_path, output_path):
    """
    Zip seluruh isi folder ke file zip tunggal.
    
    Parameters:
        folder_path (str): Path folder yang ingin di-zip
        output_path (str): Path output file zip (.zip)
    """
    # Pastikan folder ada
    if not os.path.exists(folder_path):
        raise ValueError(f"Folder '{folder_path}' tidak ditemukan!")

    # Buat zip file
    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        # os.walk untuk traverse semua subfolder & file
        for root, dirs, files in os.walk(folder_path):
            for file in files:
                file_path = os.path.join(root, file)
                # Buat relative path agar struktur folder tetap sama
                arcname = os.path.relpath(file_path, start=folder_path)
                zipf.write(file_path, arcname)
    
    print(f"✅ Folder '{folder_path}' berhasil di-zip menjadi '{output_path}'")

# =========================
# Contoh pemakaian
# =========================
folder_to_zip = "/content/drive/MyDrive/submission"
output_zip_file = "/content/drive/MyDrive/ra/submission.zip"

zip_folder(folder_to_zip, output_zip_file)
