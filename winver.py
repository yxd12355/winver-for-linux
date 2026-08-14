#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import font
import subprocess
import os
import getpass

# ==================== 多语言配置 ====================
# 可修改此变量为 'zh' 或 'en' 切换语言
LANG = 'zh'  # 支持 'zh' (中文) 或 'en' (英文)

# 所有可翻译文本
STRINGS = {
    'window_title': {
        'zh': '关于 GNU/Linux',
        'en': 'About GNU/Linux'
    },
    'os_name_label': {
        'zh': 'GNU/Linux 操作系统',
        'en': 'GNU/Linux Operating System'
    },
    'version_prefix': {
        'zh': '版本',
        'en': 'Version'
    },
    'kernel_prefix': {
        'zh': '基于 Linux 内核',
        'en': 'based on Linux kernel'
    },
    'copyright': {
        'zh': '© 自由软件基金会（FSF）及各自版权所有者。保留所有权利。',
        'en': '© Free Software Foundation (FSF) and respective copyright holders. All rights reserved.'
    },
    'law': {
        'zh': '\n\n\nGNU/Linux 操作系统及其用户界面受各国商标法和其他待颁布或已颁布的知识产权法保护。',
        'en': '\n\n\nGNU/Linux operating system and its user interface are protected by trademark laws and other enacted or pending intellectual property laws in various countries.'
    },
    'license': {
        'zh': '根据 GNU 通用公共许可证（GPL）第 3 版及其他开源许可协议，许可如下用户使用本产品：',
        'en': 'Licensed to the following user under the GNU General Public License (GPL) version 3 and other open source license terms:'
    },
    'user_prefix': {
        'zh': '\n\n\n许可给：',
        'en': '\n\n\nLicensed to:'
    },
    'button_ok': {
        'zh': '确定',
        'en': 'OK'
    }
}

# ==================== 核心功能 ====================

try:
    from PIL import Image, ImageTk
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

def get_system_info():
    info = {
        'name': 'Unknown GNU/Linux Distrubtion',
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
    root.title(STRINGS['window_title'][LANG])
    root.geometry("560x600")          # 适当加宽，适应英文长文本
    root.resizable(False, False)

    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'+{x}+{y}')

    main_frame = tk.Frame(root, padx=20, pady=20)
    main_frame.pack(fill=tk.BOTH, expand=True)

    # 列配置：第0列固定，第1列自适应
    main_frame.grid_columnconfigure(0, weight=0)
    main_frame.grid_columnconfigure(1, weight=1)  # 让右侧名称占据剩余空间

    row = 0

    # ---------- 第一行：Logo + 发行版名称 ----------
    logo_img = load_logo(info['id'], size=(90, 90))
    if logo_img:
        icon_label = tk.Label(main_frame, image=logo_img, bg=root.cget('bg'))
        icon_label.image = logo_img
    else:
        icon_label = tk.Label(main_frame, text="🐧", font=("Segoe UI Emoji", 48), bg=root.cget('bg'))
    icon_label.grid(row=row, column=0, sticky='nw', padx=(0, 15), pady=(0, 10))

    name_font = font.Font(family="Arial", size=20, weight="bold")
    name_label = tk.Label(
        main_frame,
        text=info['name'],
        font=name_font,
        anchor='w',
        justify='left'
    )
    name_label.grid(row=row, column=1, sticky='w', pady=(0, 10))

    # 从下一行起，所有内容放在第0列，跨两列，左对齐
    row += 1

    # ---------- 其余文本 ----------
    os_label = tk.Label(main_frame, text=STRINGS['os_name_label'][LANG], anchor='w', font=("Arial", 10))
    os_label.grid(row=row, column=0, columnspan=2, sticky='w', pady=(0, 5))
    row += 1

    # 版本与内核（组合动态数据）
    version_text = f"{STRINGS['version_prefix'][LANG]} {info['version']}（{STRINGS['kernel_prefix'][LANG]} {info['kernel']}）"
    ver_label = tk.Label(main_frame, text=version_text, anchor='w', font=("Arial", 9))
    ver_label.grid(row=row, column=0, columnspan=2, sticky='w', pady=(0, 10))
    row += 1

    # 版权
    copyright_label = tk.Label(
        main_frame,
        text=STRINGS['copyright'][LANG],
        anchor='w',
        font=("Arial", 9),
        wraplength=480,
        justify='left'
    )
    copyright_label.grid(row=row, column=0, columnspan=2, sticky='w', pady=(0, 5))
    row += 1

    # 法律
    law_label = tk.Label(
        main_frame,
        text=STRINGS['law'][LANG],
        anchor='w',
        font=("Arial", 9),
        wraplength=480,
        justify='left'
    )
    law_label.grid(row=row, column=0, columnspan=2, sticky='w', pady=(0, 10))
    row += 1

    # 许可证
    license_label = tk.Label(
        main_frame,
        text=STRINGS['license'][LANG],
        anchor='w',
        font=("Arial", 9),
        wraplength=480,
        justify='left'
    )
    license_label.grid(row=row, column=0, columnspan=2, sticky='w', pady=(0, 5))
    row += 1

    # 用户名（带前缀）
    user_text = f"{STRINGS['user_prefix'][LANG]}\n\n {info['user']}"
    user_label = tk.Label(
        main_frame,
        text=user_text,
        anchor='w',
        font=("Arial", 10, "bold")
    )
    user_label.grid(row=row, column=0, columnspan=2, sticky='w', pady=(0, 20))
    row += 1

    # 底部按钮
    button_frame = tk.Frame(root)
    button_frame.pack(side=tk.BOTTOM, pady=15)
    ok_button = tk.Button(button_frame, text=STRINGS['button_ok'][LANG], command=root.destroy, width=12, height=1)
    ok_button.pack()

    root.mainloop()

if __name__ == "__main__":
    show_winver()
