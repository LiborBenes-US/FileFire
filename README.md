# FileFire 🔥

A blazing fast, lightweight, ad-free local file and text transfer tool. Move snippets, links, images, and documents instantly between your PC and Android phone directly over your home Wi-Fi network.

No cloud uploads, no registration, no tracking, and no size limits. Your data stays entirely in your room.

---

## ✨ Supported Formats & Directions

FileFire acts as a universal local pipeline. Because it handles raw binary streams, it can transfer **any file format** (including `.png`, `.jpg`, `.jpeg`, `.txt`, `.py`, `.pdf`, `.mp3`, and `.zip`).

### ➡️ From PC to Android Phone
- **Pasted Text:** Copy articles, notes, URLs, or Facebook posts on your PC and drop them into the text box to view them instantly on your phone.
- **Images:** Wirelessly sync photos directly to your mobile browser.
- **Documents & Code:** Send raw files like `.txt` logs or `.py` script files straight into your phone's workspace (compatible with Google Workspace/Docs).

### ⬅️ From Android Phone to PC
- **Mobile Clipboard:** Paste links or text blocks from your phone's chat apps or social media straight to your desktop.
- **Camera & Downloads:** Upload phone camera snapshots or downloaded images directly into a dedicated folder on your Windows Desktop.
- **Raw Files:** Transfer device logs or documents back to your workstation seamlessly.

---

## 🚀 Execution & Setup Guide

### 💻 1. On your Windows Laptop (The Host)
You only need to set this up once on your machine.

1. Download `app.py` and `run_filefire.bat` into the same folder on your computer.
2. Double-click the `run_filefire.bat` file. 
   - *Note: This script automatically checks your Python setup, installs Flask if missing, boots up the server, and automatically opens your PC browser to the application.*
3. Keep the terminal window open while transferring files.
4. Find your laptop's local IP address by opening a new Command Prompt window, typing `ipconfig`, and looking for the **IPv4 Address** (e.g., `192.168.1.X`).

### 📱 2. On your Android Phone (The Client)
Your phone does not require any application installations or compilation steps.

1. Ensure your Android device (e.g., Motorola G22) is on the **same Wi-Fi connection** as your laptop.
2. Open your preferred mobile browser (highly optimized for Firefox Nightly or Google Chrome).
3. Type your computer's IP address directly into the URL address bar followed by the port:
   ```text
   http://<YOUR_COMPUTER_IP>:5000
   ```
4. **Pro-Tip:** To make it feel like a native mobile app, tap the **three dots menu** inside Firefox Nightly and select **"Add to Home screen"**. 

---

## 🔄 Daily Workflow
- **Where do items go?** Typed or pasted text blocks appear under **Pasted Texts**. Actual document files (like `.txt` files or `.py` scripts) and images appear under **Shared Files & Documents**.
- **Viewing Updates:** The application relies on user-triggered refreshes to remain lightweight. When you send something new from your PC, simply tap the big green **🔄 Tap to Refresh** button at the top of your phone screen to instantly see it.
- **Saving & Editing:** Images can be saved normally. For uploaded `.txt` or `.py` files, tap download, clear the security warning by clicking **Keep**, and open the file using **Google Workspace / Google Docs** to read and edit it.

## 📂 Folder Architecture
When you launch FileFire, it automatically maps out a structural directory right on your Windows Desktop to sort your assets:
```text
Desktop/
└── TransferredFiles/
    ├── Files/   <-- Houses your images, scripts (.py), and document uploads
    └── Texts/   <-- Houses your quick pasted text blocks (.txt logs)
```

## 🗑 Cleaning House
When your desktop folder becomes cluttered, simply tap the red **🗑 Clear All History** button at the bottom of the webpage interface from either device to wipe the local server folders completely clean.

## 📄 License
This codebase is completely open-source and free to adapt under the MIT License.

Application Developer: Dr. Libor Benes, M.A.  
Code Generation: Google AI Mode  
Date: August 24, 2026
