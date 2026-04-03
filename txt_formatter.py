import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

def process_file(file_path):
    """处理txt文件，按要求格式化每一行"""
    result_lines = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except Exception as e:
        return [f"读取文件失败：{str(e)}"]

    # 遍历每一行处理
    for line_num, line in enumerate(lines, start=1):
        line = line.strip()
        # 跳过空行
        if not line:
            continue

        try:
            # 按空格分割
            parts = line.split()
            # 取最后6个元素
            last_six = parts[-6:]

            # 校验必须刚好6个元素
            if len(last_six) != 6:
                raise ValueError(f"需要6个元素，实际只有{len(last_six)}个")

            # 前4个拼接成一个
            part1 = ''.join(last_six[0:4])
            # 第5、6个单独
            part2 = last_six[4]
            part3 = last_six[5]

            # 用 | 拼接
            final_line = f"{part1}|{part2}|{part3}"
            result_lines.append(final_line)

        except Exception as e:
            # 处理出错的行
            result_lines.append(f"第{line_num}行处理错误")

    return result_lines

def select_file():
    """选择文件并处理"""
    file_path = filedialog.askopenfilename(
        title="选择TXT文本文件",
        filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")]
    )
    if not file_path:
        return

    # 处理文件
    output_text.config(state=tk.NORMAL)
    output_text.delete(1.0, tk.END)

    results = process_file(file_path)

    # 显示结果
    for res in results:
        output_text.insert(tk.END, res + "\n")

    output_text.config(state=tk.DISABLED)
    messagebox.showinfo("完成", "文件处理完成！")

# ------------------- UI界面 -------------------
root = tk.Tk()
root.title("TXT行数据格式化工具")
root.geometry("700x500")

# 说明标签
label = tk.Label(root, text="选择TXT文件 → 自动按行处理 → 输出格式化结果", font=("微软雅黑", 12))
label.pack(pady=10)

# 选择文件按钮
btn_select = tk.Button(
    root,
    text="选择TXT文件",
    command=select_file,
    width=15,
    height=2,
    bg="#4CAF50",
    fg="white",
    font=("微软雅黑", 10)
)
btn_select.pack(pady=5)

# 结果展示区域
output_text = scrolledtext.ScrolledText(
    root,
    width=80,
    height=25,
    font=("Consolas", 10)
)
output_text.pack(pady=10, padx=10)
output_text.config(state=tk.DISABLED)

# 启动界面
root.mainloop()