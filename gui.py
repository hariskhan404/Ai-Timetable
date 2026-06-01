# import tkinter as tk
# from tkinter import ttk, messagebox
# import pandas as pd
# import subprocess
# import os
# import random

# # ======================================
# # COURSE COLORS
# # ======================================

# course_colors = {}

# def get_course_color(course):
#     colors = [
#         "#D6EAF8", "#D5F5E3", "#FCF3CF",
#         "#FADBD8", "#EBDEF0", "#FDEBD0",
#         "#E8F8F5", "#F9E79F", "#F5EEF8",
#         "#D4E6F1"
#     ]
#     if course not in course_colors:
#         course_colors[course] = random.choice(colors)
#     return course_colors[course]


# # ======================================
# # GENERATE TIMETABLE
# # ======================================

# def generate_timetable():
#     try:
#         subprocess.run(
#             ["python", "genetic_algorithm_v2.py"],
#             check=True
#         )
#         messagebox.showinfo("Success", "Timetable Generated Successfully!")
#     except Exception as e:
#         messagebox.showerror("Error", str(e))


# # ======================================
# # EXPORT EXCEL
# # ======================================

# def export_excel():
#     if not os.path.exists("best_timetable.csv"):
#         messagebox.showwarning("Warning", "Generate timetable first.")
#         return
#     df = pd.read_csv("best_timetable.csv")
#     df.to_excel("best_timetable.xlsx", index=False)
#     messagebox.showinfo("Success", "Saved as best_timetable.xlsx")


# # ======================================
# # VIEW TIMETABLE
# # ======================================

# def show_timetable():
#     if not os.path.exists("best_timetable.csv"):
#         messagebox.showwarning("Warning", "Generate timetable first.")
#         return

#     for widget in timetable_frame.winfo_children():
#         widget.destroy()

#     df = pd.read_csv("best_timetable.csv")

#     semester = semester_var.get()
#     section = section_var.get()

#     if semester != "All":
#         df = df[df["Semester"].astype(str) == semester]
#     if section != "All":
#         df = df[df["Section"].astype(str) == section]

#     classes_label.config(text=f"Total Classes: {len(df)}")

#     days = ["Monday", "Tuesday", "Wednesday", "Thursday"]

#     time_slots = [
#         ("08:30:00", "10:00:00"),
#         ("10:00:00", "11:30:00"),
#         ("10:10:00", "11:00:00"),
#         ("11:00:00", "11:50:00"),
#         ("11:50:00", "12:40:00"),
#         ("12:40:00", "01:30:00"),
#         ("01:30:00", "02:20:00"),
#         ("02:20:00", "03:10:00"),
#         ("03:10:00", "04:00:00")
#     ]

#     # --- Responsive cell sizing ---
#     win_w = root.winfo_width()
#     # Total columns = 1 (day label) + len(time_slots)
#     total_cols = 1 + len(time_slots)
#     # Reserve ~120px for day column, distribute rest equally
#     day_col_w = max(100, int(win_w * 0.09))
#     slot_col_w = max(100, int((win_w - day_col_w - 20) / len(time_slots)))

#     # Convert pixel widths to approximate tk character widths (avg char ~7px)
#     day_char_w  = max(12, day_col_w  // 7)
#     slot_char_w = max(12, slot_col_w // 7)

#     # Row height scales with window height
#     win_h = root.winfo_height()
#     cell_h = max(4, int((win_h - 250) / (len(days) * 20)))

#     # Responsive font sizes
#     base_font_size = max(8, min(11, win_w // 140))
#     small_font_size = max(7, base_font_size - 1)

#     # Configure grid columns to expand
#     timetable_frame.columnconfigure(0, weight=1, minsize=day_col_w)
#     for c in range(1, total_cols):
#         timetable_frame.columnconfigure(c, weight=2, minsize=slot_col_w)
#     for r in range(len(days) + 1):
#         timetable_frame.rowconfigure(r, weight=1)

#     # --- Day Header ---
#     tk.Label(
#         timetable_frame,
#         text="DAY",
#         bg="#1F4E78",
#         fg="white",
#         font=("Segoe UI", base_font_size, "bold"),
#         relief="solid",
#         width=day_char_w
#     ).grid(row=0, column=0, sticky="nsew")

#     # --- Time Headers ---
#     for col, (start, end) in enumerate(time_slots, start=1):
#         if start == "12:40:00":
#             header_text = "BREAK"
#         else:
#             header_text = f"{start}\n{end}"

#         tk.Label(
#             timetable_frame,
#             text=header_text,
#             bg="#1F4E78",
#             fg="white",
#             font=("Segoe UI", small_font_size, "bold"),
#             relief="solid",
#             width=slot_char_w
#         ).grid(row=0, column=col, sticky="nsew")

#     # --- Days & Cells ---
#     for row, day in enumerate(days, start=1):
#         tk.Label(
#             timetable_frame,
#             text=day,
#             bg="#1F4E78",
#             fg="white",
#             font=("Segoe UI", base_font_size, "bold"),
#             relief="solid",
#             width=day_char_w
#         ).grid(row=row, column=0, sticky="nsew")

#         for col, (start, end) in enumerate(time_slots, start=1):
#             if start == "12:40:00":
#                 cell_text = "BREAK"
#                 bg = "#FFE699"
#             else:
#                 temp = df[
#                     (df["Day"] == day) &
#                     (df["Start Time"].astype(str) == start)
#                 ]
#                 if not temp.empty:
#                     course  = temp.iloc[0]["Course"]
#                     teacher = temp.iloc[0]["Teacher"]
#                     room    = temp.iloc[0]["Room"]
#                     cell_text = f"{course}\n{teacher}\n{room}"
#                     bg = get_course_color(course)
#                 else:
#                     cell_text = ""
#                     bg = "white"

#             tk.Label(
#                 timetable_frame,
#                 text=cell_text,
#                 bg=bg,
#                 relief="solid",
#                 width=slot_char_w,
#                 height=cell_h,
#                 wraplength=slot_col_w - 10,
#                 justify="center",
#                 font=("Segoe UI", small_font_size)
#             ).grid(row=row, column=col, sticky="nsew")

#     # Update scroll region after layout
#     timetable_frame.update_idletasks()
#     canvas.configure(scrollregion=canvas.bbox("all"))


# # ======================================
# # RESIZE HANDLER
# # ======================================

# _resize_after_id = None

# def on_resize(event):
#     """Debounced redraw on window resize."""
#     global _resize_after_id
#     if _resize_after_id:
#         root.after_cancel(_resize_after_id)
#     _resize_after_id = root.after(150, _do_resize)

# def _do_resize():
#     """Re-render timetable only if CSV exists."""
#     if os.path.exists("best_timetable.csv"):
#         show_timetable()
#     _update_header_font()

# def _update_header_font():
#     win_w = root.winfo_width()
#     size = max(14, min(22, win_w // 70))
#     header_label.config(font=("Segoe UI", size, "bold"))


# # ======================================
# # MAIN WINDOW
# # ======================================

# root = tk.Tk()
# root.title("University Timetable Scheduler")
# root.configure(bg="#F5F7FA")
# root.minsize(800, 500)

# # Center window at a sensible default size
# window_width  = 1400
# window_height = 820
# screen_width  = root.winfo_screenwidth()
# screen_height = root.winfo_screenheight()
# x = int((screen_width  - window_width)  / 2)
# y = int((screen_height - window_height) / 2)
# root.geometry(f"{window_width}x{window_height}+{x}+{y}")

# # Bind resize
# root.bind("<Configure>", on_resize)

# # ======================================
# # HEADER  (responsive height via pack)
# # ======================================

# header = tk.Frame(root, bg="#1F4E78")
# header.pack(fill="x")

# header_label = tk.Label(
#     header,
#     text="UNIVERSITY TIMETABLE SCHEDULER",
#     bg="#1F4E78",
#     fg="white",
#     font=("Segoe UI", 22, "bold")
# )
# header_label.pack(pady=18)

# # ======================================
# # FILTERS
# # ======================================

# filter_frame = tk.Frame(root, bg="#F5F7FA")
# filter_frame.pack(pady=8, fill="x", padx=20)

# # Centre the filter widgets inside filter_frame
# inner_filter = tk.Frame(filter_frame, bg="#F5F7FA")
# inner_filter.pack(anchor="center")

# tk.Label(inner_filter, text="Semester", bg="#F5F7FA",
#          font=("Segoe UI", 10)).grid(row=0, column=0, padx=5)

# semester_var = tk.StringVar()
# semester_combo = ttk.Combobox(
#     inner_filter,
#     textvariable=semester_var,
#     values=["All", "1","2","3","4","5","6","7","8"],
#     state="readonly",
#     width=15
# )
# semester_combo.grid(row=0, column=1, padx=10)
# semester_combo.set("All")

# tk.Label(inner_filter, text="Section", bg="#F5F7FA",
#          font=("Segoe UI", 10)).grid(row=0, column=2, padx=5)

# section_var = tk.StringVar()
# section_combo = ttk.Combobox(
#     inner_filter,
#     textvariable=section_var,
#     values=["All", "A", "B"],
#     state="readonly",
#     width=15
# )
# section_combo.grid(row=0, column=3, padx=10)
# section_combo.set("All")

# # ======================================
# # BUTTONS
# # ======================================

# button_frame = tk.Frame(root, bg="#F5F7FA")
# button_frame.pack(pady=8, fill="x", padx=20)

# inner_btn = tk.Frame(button_frame, bg="#F5F7FA")
# inner_btn.pack(anchor="center")

# style = ttk.Style()
# style.configure("Action.TButton", font=("Segoe UI", 10), padding=6)

# ttk.Button(inner_btn, text="⚙  Generate Timetable",
#            command=generate_timetable,
#            style="Action.TButton").grid(row=0, column=0, padx=10)

# ttk.Button(inner_btn, text="📅  View Timetable",
#            command=show_timetable,
#            style="Action.TButton").grid(row=0, column=1, padx=10)

# ttk.Button(inner_btn, text="📊  Export Excel",
#            command=export_excel,
#            style="Action.TButton").grid(row=0, column=2, padx=10)

# # ======================================
# # STATS
# # ======================================

# classes_label = tk.Label(
#     root,
#     text="Total Classes: 0",
#     bg="#F5F7FA",
#     font=("Segoe UI", 11, "bold")
# )
# classes_label.pack(pady=4)

# # ======================================
# # SCROLLABLE TIMETABLE  (fills remaining space)
# # ======================================

# scroll_container = tk.Frame(root, bg="white")
# scroll_container.pack(fill="both", expand=True, padx=10, pady=(0, 10))

# # Vertical + horizontal scrollbars
# scroll_y = ttk.Scrollbar(scroll_container, orient="vertical")
# scroll_y.pack(side="right", fill="y")

# scroll_x = ttk.Scrollbar(scroll_container, orient="horizontal")
# scroll_x.pack(side="bottom", fill="x")

# canvas = tk.Canvas(
#     scroll_container,
#     bg="white",
#     yscrollcommand=scroll_y.set,
#     xscrollcommand=scroll_x.set
# )
# canvas.pack(fill="both", expand=True)

# scroll_y.config(command=canvas.yview)
# scroll_x.config(command=canvas.xview)

# timetable_frame = tk.Frame(canvas, bg="white")
# canvas_window = canvas.create_window((0, 0), window=timetable_frame, anchor="nw")

# def _on_frame_configure(event):
#     canvas.configure(scrollregion=canvas.bbox("all"))

# def _on_canvas_configure(event):
#     # Stretch timetable_frame width to canvas if smaller
#     canvas.itemconfig(canvas_window, width=max(event.width, timetable_frame.winfo_reqwidth()))

# timetable_frame.bind("<Configure>", _on_frame_configure)
# canvas.bind("<Configure>", _on_canvas_configure)

# # Mouse-wheel scrolling (cross-platform)
# def _on_mousewheel(event):
#     if event.num == 4:          # Linux scroll up
#         canvas.yview_scroll(-1, "units")
#     elif event.num == 5:        # Linux scroll down
#         canvas.yview_scroll(1, "units")
#     else:                       # Windows / macOS
#         canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

# canvas.bind("<MouseWheel>", _on_mousewheel)
# canvas.bind("<Button-4>",   _on_mousewheel)
# canvas.bind("<Button-5>",   _on_mousewheel)

# root.mainloop()

# # import tkinter as tk
# # from tkinter import ttk, messagebox
# # import pandas as pd
# # import subprocess
# # import os
# # import random

# # # ======================================
# # # COURSE COLORS
# # # ======================================

# # course_colors = {}

# # def get_course_color(course):

# #     colors = [

# #         "#D6EAF8",
# #         "#D5F5E3",
# #         "#FCF3CF",
# #         "#FADBD8",
# #         "#EBDEF0",
# #         "#FDEBD0",
# #         "#E8F8F5",
# #         "#F9E79F",
# #         "#F5EEF8",
# #         "#D4E6F1"
# #     ]

# #     if course not in course_colors:

# #         course_colors[course] = random.choice(colors)

# #     return course_colors[course]


# # # ======================================
# # # GENERATE TIMETABLE
# # # ======================================

# # def generate_timetable():

# #     try:

# #         subprocess.run(
# #             ["python", "genetic_algorithm_v2.py"],
# #             check=True
# #         )

# #         messagebox.showinfo(
# #             "Success",
# #             "Timetable Generated Successfully!"
# #         )

# #     except Exception as e:

# #         messagebox.showerror(
# #             "Error",
# #             str(e)
# #         )


# # # ======================================
# # # EXPORT EXCEL
# # # ======================================

# # def export_excel():

# #     if not os.path.exists(
# #         "best_timetable.csv"
# #     ):

# #         messagebox.showwarning(
# #             "Warning",
# #             "Generate timetable first."
# #         )

# #         return

# #     df = pd.read_csv(
# #         "best_timetable.csv"
# #     )

# #     df.to_excel(
# #         "best_timetable.xlsx",
# #         index=False
# #     )

# #     messagebox.showinfo(
# #         "Success",
# #         "Saved as best_timetable.xlsx"
# #     )


# # # ======================================
# # # VIEW TIMETABLE
# # # ======================================

# # def show_timetable():

# #     if not os.path.exists(
# #         "best_timetable.csv"
# #     ):

# #         messagebox.showwarning(
# #             "Warning",
# #             "Generate timetable first."
# #         )

# #         return

# #     for widget in timetable_frame.winfo_children():

# #         widget.destroy()

# #     df = pd.read_csv(
# #         "best_timetable.csv"
# #     )

# #     semester = semester_var.get()
# #     section = section_var.get()

# #     if semester != "All":

# #         df = df[
# #             df["Semester"].astype(str)
# #             == semester
# #         ]

# #     if section != "All":

# #         df = df[
# #             df["Section"].astype(str)
# #             == section
# #         ]

# #     classes_label.config(
# #         text=f"Total Classes: {len(df)}"
# #     )

# #     days = [

# #         "Monday",
# #         "Tuesday",
# #         "Wednesday",
# #         "Thursday"

# #     ]

# #     time_slots = [

# #         ("08:30:00", "09:20:00"),
# #         ("09:20:00", "10:10:00"),
# #         ("10:10:00", "11:00:00"),
# #         ("11:00:00", "11:50:00"),
# #         ("11:50:00", "12:40:00"),
# #         ("12:40:00", "01:30:00"),
# #         ("01:30:00", "02:20:00"),
# #         ("02:20:00", "03:10:00"),
# #         ("03:10:00", "04:00:00")

# #     ]

# #     # Make timetable columns responsive
# #     timetable_frame.columnconfigure(0, weight=1, minsize=100)
# #     for col_idx in range(1, len(time_slots) + 1):
# #         timetable_frame.columnconfigure(col_idx, weight=2, minsize=120)
# #     for row_idx in range(len(days) + 1):
# #         timetable_frame.rowconfigure(row_idx, weight=1)

# #     # Day Header

# #     tk.Label(

# #         timetable_frame,

# #         text="DAY",

# #         bg="#1F4E78",

# #         fg="white",

# #         font=("Segoe UI", 10, "bold"),

# #         relief="solid",

# #         width=15

# #     ).grid(
# #         row=0,
# #         column=0,
# #         sticky="nsew"
# #     )

# #     # Time Headers

# #     for col, (start, end) in enumerate(
# #         time_slots,
# #         start=1
# #     ):

# #         if start == "12:40:00":

# #             header_text = "BREAK"

# #         else:

# #             header_text = (
# #                 f"{start}\n{end}"
# #             )

# #         tk.Label(

# #             timetable_frame,

# #             text=header_text,

# #             bg="#1F4E78",

# #             fg="white",

# #             font=("Segoe UI", 9, "bold"),

# #             relief="solid",

# #             width=18

# #         ).grid(
# #             row=0,
# #             column=col,
# #             sticky="nsew"
# #         )

# #     # Days

# #     for row, day in enumerate(
# #         days,
# #         start=1
# #     ):

# #         tk.Label(

# #             timetable_frame,

# #             text=day,

# #             bg="#1F4E78",

# #             fg="white",

# #             font=("Segoe UI", 10, "bold"),

# #             relief="solid",

# #             width=15

# #         ).grid(
# #             row=row,
# #             column=0,
# #             sticky="nsew"
# #         )

# #         for col, (start, end) in enumerate(
# #             time_slots,
# #             start=1
# #         ):

# #             if start == "12:40:00":

# #                 cell_text = "BREAK"

# #                 bg = "#FFE699"

# #             else:

# #                 temp = df[
# #                     (df["Day"] == day)
# #                     &
# #                     (
# #                         df["Start Time"]
# #                         .astype(str)
# #                         == start
# #                     )
# #                 ]

# #                 if not temp.empty:

# #                     course = temp.iloc[0]["Course"]

# #                     teacher = temp.iloc[0]["Teacher"]

# #                     room = temp.iloc[0]["Room"]

# #                     cell_text = (

# #                         f"{course}\n"
# #                         f"{teacher}\n"
# #                         f"{room}"

# #                     )

# #                     bg = get_course_color(
# #                         course
# #                     )

# #                 else:

# #                     cell_text = ""

# #                     bg = "white"

# #             tk.Label(

# #                 timetable_frame,

# #                 text=cell_text,

# #                 bg=bg,

# #                 relief="solid",

# #                 width=18,

# #                 height=5,

# #                 wraplength=150,

# #                 justify="center"

# #             ).grid(
# #                 row=row,
# #                 column=col,
# #                 sticky="nsew"
# #             )


# # # ======================================
# # # MAIN WINDOW
# # # ======================================

# # root = tk.Tk()

# # window_width = 1500
# # window_height = 850

# # screen_width = root.winfo_screenwidth()
# # screen_height = root.winfo_screenheight()

# # x = int(
# #     (screen_width - window_width) / 2
# # )

# # y = int(
# #     (screen_height - window_height) / 2
# # )

# # root.geometry(
# #     f"{window_width}x{window_height}+{x}+{y}"
# # )

# # root.minsize(800, 500)

# # root.title(
# #     "University Timetable Scheduler"
# # )

# # root.configure(
# #     bg="#F5F7FA"
# # )

# # # ======================================
# # # ROOT LAYOUT — responsive rows/columns
# # # ======================================

# # root.columnconfigure(0, weight=1)
# # root.rowconfigure(0, weight=0)  # header
# # root.rowconfigure(1, weight=0)  # filters
# # root.rowconfigure(2, weight=0)  # buttons
# # root.rowconfigure(3, weight=0)  # stats label
# # root.rowconfigure(4, weight=1)  # timetable canvas — expands

# # # ======================================
# # # HEADER
# # # ======================================

# # header = tk.Frame(
# #     root,
# #     bg="#1F4E78",
# #     height=80
# # )

# # header.grid(
# #     row=0,
# #     column=0,
# #     sticky="ew"
# # )

# # header.columnconfigure(0, weight=1)

# # tk.Label(

# #     header,

# #     text="UNIVERSITY TIMETABLE SCHEDULER",

# #     bg="#1F4E78",

# #     fg="white",

# #     font=("Segoe UI", 22, "bold")

# # ).grid(
# #     row=0,
# #     column=0,
# #     pady=20
# # )

# # # ======================================
# # # FILTERS
# # # ======================================

# # filter_frame = tk.Frame(
# #     root,
# #     bg="#F5F7FA"
# # )

# # filter_frame.grid(
# #     row=1,
# #     column=0,
# #     sticky="ew",
# #     pady=10
# # )

# # filter_frame.columnconfigure(0, weight=1)
# # filter_frame.columnconfigure(1, weight=1)
# # filter_frame.columnconfigure(2, weight=1)
# # filter_frame.columnconfigure(3, weight=1)
# # filter_frame.columnconfigure(4, weight=1)

# # tk.Label(
# #     filter_frame,
# #     text="Semester",
# #     bg="#F5F7FA"
# # ).grid(
# #     row=0,
# #     column=1,
# #     padx=5,
# #     sticky="e"
# # )

# # semester_var = tk.StringVar()

# # semester_combo = ttk.Combobox(

# #     filter_frame,

# #     textvariable=semester_var,

# #     values=[
# #         "All",
# #         "1","2","3","4",
# #         "5","6","7","8"
# #     ],

# #     state="readonly",

# #     width=15
# # )

# # semester_combo.grid(
# #     row=0,
# #     column=2,
# #     padx=10,
# #     sticky="ew"
# # )

# # semester_combo.set("All")

# # tk.Label(
# #     filter_frame,
# #     text="Section",
# #     bg="#F5F7FA"
# # ).grid(
# #     row=0,
# #     column=3,
# #     padx=5,
# #     sticky="e"
# # )

# # section_var = tk.StringVar()

# # section_combo = ttk.Combobox(

# #     filter_frame,

# #     textvariable=section_var,

# #     values=[
# #         "All",
# #         "A",
# #         "B"
# #     ],

# #     state="readonly",

# #     width=15
# # )

# # section_combo.grid(
# #     row=0,
# #     column=4,
# #     padx=10,
# #     sticky="ew"
# # )

# # section_combo.set("All")

# # # ======================================
# # # BUTTONS
# # # ======================================

# # button_frame = tk.Frame(
# #     root,
# #     bg="#F5F7FA"
# # )

# # button_frame.grid(
# #     row=2,
# #     column=0,
# #     sticky="ew",
# #     pady=10
# # )

# # button_frame.columnconfigure(0, weight=1)
# # button_frame.columnconfigure(1, weight=1)
# # button_frame.columnconfigure(2, weight=1)
# # button_frame.columnconfigure(3, weight=1)
# # button_frame.columnconfigure(4, weight=1)

# # ttk.Button(

# #     button_frame,

# #     text="Generate Timetable",

# #     command=generate_timetable

# # ).grid(
# #     row=0,
# #     column=1,
# #     padx=10,
# #     sticky="ew"
# # )

# # ttk.Button(

# #     button_frame,

# #     text="View Timetable",

# #     command=show_timetable

# # ).grid(
# #     row=0,
# #     column=2,
# #     padx=10,
# #     sticky="ew"
# # )

# # ttk.Button(

# #     button_frame,

# #     text="Export Excel",

# #     command=export_excel

# # ).grid(
# #     row=0,
# #     column=3,
# #     padx=10,
# #     sticky="ew"
# # )

# # # ======================================
# # # STATS
# # # ======================================

# # classes_label = tk.Label(

# #     root,

# #     text="Total Classes: 0",

# #     bg="#F5F7FA",

# #     font=("Segoe UI", 11, "bold")

# # )

# # classes_label.grid(
# #     row=3,
# #     column=0,
# #     pady=5,
# #     sticky="ew"
# # )

# # # ======================================
# # # SCROLLABLE TIMETABLE — responsive
# # # ======================================

# # scroll_container = tk.Frame(root, bg="white")

# # scroll_container.grid(
# #     row=4,
# #     column=0,
# #     sticky="nsew",
# #     padx=0,
# #     pady=0
# # )

# # scroll_container.columnconfigure(0, weight=1)
# # scroll_container.rowconfigure(0, weight=1)

# # canvas = tk.Canvas(
# #     scroll_container,
# #     bg="white"
# # )

# # canvas.grid(
# #     row=0,
# #     column=0,
# #     sticky="nsew"
# # )

# # scroll_y = ttk.Scrollbar(
# #     scroll_container,
# #     orient="vertical",
# #     command=canvas.yview
# # )

# # scroll_y.grid(
# #     row=0,
# #     column=1,
# #     sticky="ns"
# # )

# # scroll_x = ttk.Scrollbar(
# #     scroll_container,
# #     orient="horizontal",
# #     command=canvas.xview
# # )

# # scroll_x.grid(
# #     row=1,
# #     column=0,
# #     sticky="ew"
# # )

# # canvas.configure(
# #     yscrollcommand=scroll_y.set,
# #     xscrollcommand=scroll_x.set
# # )

# # timetable_frame = tk.Frame(
# #     canvas,
# #     bg="white"
# # )

# # canvas_window = canvas.create_window(
# #     (0, 0),
# #     window=timetable_frame,
# #     anchor="nw"
# # )

# # timetable_frame.bind(

# #     "<Configure>",

# #     lambda e: canvas.configure(
# #         scrollregion=canvas.bbox("all")
# #     )
# # )

# # # Keep canvas window width in sync with canvas width
# # def on_canvas_resize(event):
# #     canvas.itemconfig(canvas_window, width=event.width)

# # canvas.bind("<Configure>", on_canvas_resize)

# # # Mouse-wheel scrolling (cross-platform)
# # def on_mousewheel(event):
# #     if event.num == 4:          # Linux scroll up
# #         canvas.yview_scroll(-1, "units")
# #     elif event.num == 5:        # Linux scroll down
# #         canvas.yview_scroll(1, "units")
# #     else:                       # Windows / macOS
# #         canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

# # canvas.bind("<MouseWheel>", on_mousewheel)
# # canvas.bind("<Button-4>", on_mousewheel)
# # canvas.bind("<Button-5>", on_mousewheel)

# # root.mainloop()

import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import subprocess
import os
import random

# ======================================
# THEME & CONSTANTS
# ======================================
COLORS = {
    "primary": "#2C3E50",
    "accent": "#3498DB",
    "bg_light": "#F8F9FA",
    "text_dark": "#212529",
    "white": "#FFFFFF",
    "break": "#FEEFB3",
    "header_bg": "#1A252F",
    "section_sep": "#E74C3C" # Red accent for semester headers
}

COURSE_COLORS = {}

def get_course_color(course):
    palette = ["#D1E9F6", "#F6EACB", "#F1D3CE", "#E5E1DA", "#D0E8C5", "#FFF2D7", "#E1AFD1", "#FFE6E6"]
    if course not in COURSE_COLORS:
        COURSE_COLORS[course] = random.choice(palette)
    return COURSE_COLORS[course]

# ======================================
# LOGIC WRAPPERS
# ======================================

def generate_timetable():
    try:
        status_label.config(text="Status: Generating... Please wait.", fg=COLORS["accent"])
        root.update()
        subprocess.run(["python", "genetic_algorithm_v2.py"], check=True)
        messagebox.showinfo("Success", "Timetable Algorithm Executed Successfully!")
        status_label.config(text="Status: Timetable Ready", fg="green")
        show_timetable()
    except Exception as e:
        status_label.config(text="Status: Error Occurred", fg="red")
        messagebox.showerror("Error", f"Could not run algorithm: {str(e)}")

def export_excel():
    if not os.path.exists("best_timetable.csv"):
        messagebox.showwarning("Warning", "Generate timetable first.")
        return
    try:
        df = pd.read_csv("best_timetable.csv")
        df.to_excel("best_timetable.xlsx", index=False)
        messagebox.showinfo("Export Success", "Saved as 'best_timetable.xlsx'")
    except Exception as e:
        messagebox.showerror("Error", f"Export failed: {e}")

# ======================================
# UI RENDERING ENGINE (GROUPED VIEW)
# ======================================

def render_single_table(parent, dataframe, title):
    """Renders a specific semester/section table block."""
    container = tk.Frame(parent, bg="white", pady=15)
    container.pack(fill="x", padx=10)

    # Table Header (e.g., SEMESTER 1 - SECTION A)
    tk.Label(container, text=title.upper(), font=("Helvetica", 12, "bold"), 
             bg="white", fg=COLORS["section_sep"]).pack(anchor="w", pady=(0, 10))

    table_frame = tk.Frame(container, bg="#BDC3C7")
    table_frame.pack(fill="x")

    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    time_slots = [
        ("08:30:00", "10:00:00"), ("10:00:00", "11:30:00"),
        ("11:30:00", "12:40:00"), ("12:40:00", "01:30:00"), 
        ("01:30:00", "02:20:00"), ("02:20:00", "03:10:00"), ("03:10:00", "04:00:00")
    ]

    # Time Headers
    tk.Label(table_frame, text="DAY", font=("Helvetica", 8, "bold"), bg=COLORS["header_bg"], fg="white", width=12).grid(row=0, column=0, sticky="nsew", padx=1, pady=1)
    for col, (start, end) in enumerate(time_slots, start=1):
        lbl_text = "BREAK" if start == "12:40:00" else f"{start[:-3]}-{end[:-3]}"
        tk.Label(table_frame, text=lbl_text, font=("Helvetica", 8, "bold"), bg=COLORS["header_bg"], fg="white", width=15).grid(row=0, column=col, sticky="nsew", padx=1, pady=1)

    # Grid Content
    for row_idx, day in enumerate(days, start=1):
        tk.Label(table_frame, text=day, font=("Helvetica", 8, "bold"), bg=COLORS["primary"], fg="white").grid(row=row_idx, column=0, sticky="nsew", padx=1, pady=1)
        
        for col_idx, (start, end) in enumerate(time_slots, start=1):
            if start == "12:40:00":
                cell_bg, cell_text, f_color = COLORS["break"], "BREAK", COLORS["primary"]
            else:
                match = dataframe[(dataframe["Day"] == day) & (dataframe["Start Time"].astype(str) == start)]
                if not match.empty:
                    course = match.iloc[0]["Course"]
                    cell_text = f"{course}\n{match.iloc[0]['Teacher']}\n{match.iloc[0]['Room']}"
                    cell_bg = get_course_color(course)
                    f_color = COLORS["text_dark"]
                else:
                    cell_text, cell_bg, f_color = "", COLORS["white"], COLORS["text_dark"]

            tk.Label(table_frame, text=cell_text, bg=cell_bg, fg=f_color, font=("Segoe UI", 8), 
                     relief="flat", height=3, justify="center").grid(row=row_idx, column=col_idx, sticky="nsew", padx=1, pady=1)

def show_timetable():
    if not os.path.exists("best_timetable.csv"):
        return

    for widget in timetable_frame.winfo_children():
        widget.destroy()

    df = pd.read_csv("best_timetable.csv")
    
    selected_sem = semester_var.get()
    selected_sec = section_var.get()

    # Determine which combinations to show
    semesters = [selected_sem] if selected_sem != "All" else sorted(df["Semester"].unique())
    sections = [selected_sec] if selected_sec != "All" else ["A", "B"] # Forced to A and B only

    total_displayed = 0
    for sem in semesters:
        for sec in sections:
            subset = df[(df["Semester"].astype(str) == str(sem)) & (df["Section"].astype(str) == str(sec))]
            if not subset.empty:
                render_single_table(timetable_frame, subset, f"Semester {sem} — Section {sec}")
                total_displayed += len(subset)

    classes_label.config(text=f"Total Sessions Displayed: {total_displayed}")
    timetable_frame.update_idletasks()
    canvas.configure(scrollregion=canvas.bbox("all"))

# ======================================
# MAIN APPLICATION WINDOW
# ======================================

root = tk.Tk()
root.title("Nexus Academic Scheduler")
root.geometry("1350x850")
root.configure(bg=COLORS["bg_light"])

style = ttk.Style()
style.theme_use("clam")
style.configure("Action.TButton", font=("Helvetica", 10, "bold"), padding=10)

# Header
header_frame = tk.Frame(root, bg=COLORS["primary"], height=70)
header_frame.pack(fill="x")
tk.Label(header_frame, text="ACADEMIC TIMETABLE MANAGER", font=("Helvetica", 18, "bold"), bg=COLORS["primary"], fg="white").pack(side="left", padx=30, pady=15)
status_label = tk.Label(header_frame, text="Status: Ready", font=("Helvetica", 10), bg=COLORS["primary"], fg="#BDC3C7")
status_label.pack(side="right", padx=30)

# Control Panel
control_panel = tk.Frame(root, bg=COLORS["white"])
control_panel.pack(fill="x", padx=20, pady=15)

filter_group = tk.LabelFrame(control_panel, text=" Selection Filters ", bg="white", padx=15, pady=10)
filter_group.pack(side="left", padx=10)

tk.Label(filter_group, text="Semester:", bg="white").pack(side="left")
semester_var = tk.StringVar(value="All")
ttk.Combobox(filter_group, textvariable=semester_var, values=["All"]+[str(i) for i in range(1,9)], width=8, state="readonly").pack(side="left", padx=5)

tk.Label(filter_group, text="Section:", bg="white").pack(side="left", padx=(10,0))
section_var = tk.StringVar(value="All")
ttk.Combobox(filter_group, textvariable=section_var, values=["All", "A", "B"], width=8, state="readonly").pack(side="left", padx=5)

btn_group = tk.Frame(control_panel, bg="white")
btn_group.pack(side="right", pady=10)

ttk.Button(btn_group, text="Generate New", style="Action.TButton", command=generate_timetable).pack(side="left", padx=5)
ttk.Button(btn_group, text="Refresh View", style="Action.TButton", command=show_timetable).pack(side="left", padx=5)
ttk.Button(btn_group, text="Export Excel", style="Action.TButton", command=export_excel).pack(side="left", padx=5)

classes_label = tk.Label(root, text="", font=("Helvetica", 9, "italic"), bg=COLORS["bg_light"])
classes_label.pack(anchor="w", padx=30)

# Scrollable Area
container = tk.Frame(root, bg="#BDC3C7", bd=1)
container.pack(fill="both", expand=True, padx=20, pady=(5, 20))

canvas = tk.Canvas(container, bg="white", highlightthickness=0)
v_scroll = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
h_scroll = ttk.Scrollbar(container, orient="horizontal", command=canvas.xview)
timetable_frame = tk.Frame(canvas, bg="white")

canvas.create_window((0, 0), window=timetable_frame, anchor="nw", width=1300) 
canvas.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)

v_scroll.pack(side="right", fill="y")
h_scroll.pack(side="bottom", fill="x")
canvas.pack(side="left", fill="both", expand=True)

# Start App
if os.path.exists("best_timetable.csv"):
    show_timetable()

root.mainloop()