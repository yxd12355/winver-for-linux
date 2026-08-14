#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import font
import subprocess
import os
import getpass

try:
    from PIL import Image, ImageTk
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

def get_system_info():
    info = {
        'name': '通用 GNU/Linux',
        'version': '未知版本',
        'kernel': '未知',
        'arch': '未知',
        'user': getpass.getuser(),
        'id': 'unknown'
    }

    os_release_path = '/etc/os-release'
    if os.path.exists(os_release_path):
        with open(os_release_path, 'r') as f:
            for line in f:
                line = line.strip()
                if line.startswith('PRETTY_NAME='):
                    pretty = line.split('=', 1)[1].strip('"\'')
                    info['name'] = pretty
                elif line.startswith('VERSION_ID='):
                    ver = line.split('=', 1)[1].strip('"\'')
                    info['version'] = ver
                elif line.startswith('ID='):
                    distro_id = line.split('=', 1)[1].strip('"\'')
                    info['id'] = distro_id.lower()
                elif line.startswith('NAME=') and info['name'] == '通用 GNU/Linux':
                    name = line.split('=', 1)[1].strip('"\'')
                    info['name'] = name
    else:
        try:
            output = subprocess.check_output(['lsb_release', '-ds'], universal_newlines=True).strip()
            if output:
                info['name'] = output
        except:
            pass

    try:
        info['kernel'] = subprocess.check_output(['uname', '-r'], universal_newlines=True).strip()
    except:
        pass
    try:
        info['arch'] = subprocess.check_output(['uname', '-m'], universal_newlines=True).strip()
    except:
        pass
    return info

def load_logo(distro_id, size=(80, 80)):
    if not HAS_PIL:
        return None
    script_dir = os.path.dirname(os.path.abspath(__file__))
    logo_dir = os.path.join(script_dir, 'logos')
    logo_path = os.path.join(logo_dir, f"{distro_id}.png")
    if not os.path.exists(logo_path):
        default_path = os.path.join(logo_dir, 'default.png')
        if os.path.exists(default_path):
            logo_path = default_path
        else:
            return None
    try:
        img = Image.open(logo_path)
        img.thumbnail(size, Image.Resampling.LANCZOS)
        photo = ImageTk.PhotoImage(img)
        return photo
    except Exception:
        return None

def show_winver():
    info = get_system_info()

    root = tk.Tk()
    root.title("关于 GNU/Linux")
    root.geometry("500x500")
    root.resizable(False, False)

    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'+{x}+{y}')

    main_frame = tk.Frame(root, padx=20, pady=20)
    main_frame.pack(fill=tk.BOTH, expand=True)

    # 列配置：第0列（Logo）宽度固定，第1列（名称）自适应内容，不扩展
    main_frame.grid_columnconfigure(0, weight=0)  # Logo列不扩展
    main_frame.grid_columnconfigure(1, weight=0)  # 名称列不扩展，紧挨Logo

    row = 0

    # ---------- 第一行：Logo 在左，发行版名称紧挨其右侧 ----------
    logo_img = load_logo(info['id'], size=(90, 90))
    if logo_img:
        icon_label = tk.Label(main_frame, image=logo_img, bg=root.cget('bg'))
        icon_label.image = logo_img
    else:
        icon_label = tk.Label(main_frame, text="🐧", font=("Segoe UI Emoji", 48), bg=root.cget('bg'))
    icon_label.grid(row=row, column=0, sticky='nw', padx=(0, 10), pady=(0, 10))

    # 发行版名称，放在第1列，左对齐，不扩展，紧挨Logo
    name_font = font.Font(family="Arial", size=20, weight="bold")
    name_label = tk.Label(
        main_frame,
        text=info['name'],
        font=name_font,
        anchor='w',
        justify='left'
    )
    name_label.grid(row=row, column=1, sticky='w', pady=(0, 10))

    # 从下一行开始，所有文本放置在第0列，并跨两列（columnspan=2），从左侧开始
    row += 1

    # ---------- 其余文本全部左对齐，从窗口最左侧开始 ----------
    os_label = tk.Label(main_frame, text="GNU/Linux 操作系统", anchor='w', font=("Arial", 10))
    os_label.grid(row=row, column=0, columnspan=2, sticky='w', pady=(0, 5))
    row += 1

    ver_kernel_text = f"版本 {info['version']}（OS内核版本 {info['kernel']}）"
    ver_label = tk.Label(main_frame, text=ver_kernel_text, anchor='w', font=("Arial", 9))
    ver_label.grid(row=row, column=0, columnspan=2, sticky='w', pady=(0, 10))
    row += 1

    copyright_text = "© 自由软件基金会（FSF）及各自版权所有者。保留所有权利。"
    copyright_label = tk.Label(
        main_frame,
        text=copyright_text,
        anchor='w',
        font=("Arial", 9),
        wraplength=450,
        justify='left'
    )
    copyright_label.grid(row=row, column=0, columnspan=2, sticky='w', pady=(0, 5))
    row += 1

    law_text = "GNU/Linux 操作系统及其用户界面受各国商标法和其他待颁布或已颁布的知识产权法保护。"
    law_label = tk.Label(
        main_frame,
        text=law_text,
        anchor='w',
        font=("Arial", 9),
        wraplength=450,
        justify='left'
    )
    law_label.grid(row=row, column=0, columnspan=2, sticky='w', pady=(0, 10))
    row += 1

    gpl_text = "\n\n\n\n\n\n\n\n根据 GNU 通用公共许可证（GPL）第 3 版及其他开源许可协议，许可如下用户使用本产品："
    gpl_label = tk.Label(
        main_frame,
        text=gpl_text,
        anchor='w',
        font=("Arial", 9),
        wraplength=450,
        justify='left'
    )
    gpl_label.grid(row=row, column=0, columnspan=2, sticky='w', pady=(0, 5))
    row += 1

    user_label = tk.Label(
        main_frame,
        text=f"      {info['user']}",
        anchor='w',
        font=("Arial", 10, "bold")
    )
    user_label.grid(row=row, column=0, columnspan=2, sticky='w', pady=(0, 20))
    row += 1

    # 底部确定按钮
    button_frame = tk.Frame(root)
    button_frame.pack(side=tk.BOTTOM, pady=15)
    ok_button = tk.Button(button_frame, text="确定", command=root.destroy, width=9, height=1)
    ok_button.pack()

    root.mainloop()

if __name__ == "__main__":
    show_winver()