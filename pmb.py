import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


class Project:
    def __init__(self, name, desc, deadline_date, deadline_time, status):
        self.name = name
        self.desc = desc
        self.deadline_date = deadline_date
        self.deadline_time = deadline_time
        self.status = status

    def remaining_time(self):
        try:
            deadline_str = f"{self.deadline_date} {self.deadline_time}"
            deadline = datetime.strptime(deadline_str, "%d-%m-%Y %H:%M")
            now = datetime.now()
            diff = deadline - now
            if diff.total_seconds() < 0:
                return "00:00:00"
            else:
                h, rem = divmod(int(diff.total_seconds()), 3600)
                m, s = divmod(rem, 60)
                return f"{h:02d}:{m:02d}:{s:02d}"
        except:
            return "Error"


class ProjectManagerApp:
    STATUS_COLORS = {
        'Belum Dimulai': '#D3D3D3',
        'Berjalan': '#FF6347',
        'Selesai': '#32CD32'
    }

    def __init__(self, root):
        self.root = root
        self.root.title("Manajemen Proyek Belajar - Jawa Timur (Lamongan)")
        self.root.geometry("900x650")
        self.projects = []

        self.cover_frame = ttk.Frame(root)
        self.cover_frame.pack(fill='both', expand=True)

        title_label = ttk.Label(
            self.cover_frame,
            text="Project Manajemen Belajar\nJawa Timur - Lamongan",
            font=("Helvetica", 30, "bold"),
            foreground="#0B5394",
            justify='center'
        )
        title_label.pack(pady=100)

        start_button = ttk.Button(
            self.cover_frame,
            text="Mulai",
            command=self.show_main_app
        )
        start_button.pack(pady=30)

        self.main_frame = ttk.Frame(root)
        self.setup_main_frame()

    def setup_main_frame(self):
        form_frame = ttk.Frame(self.main_frame, padding=(15, 10))
        form_frame.pack(fill='x', padx=20, pady=10)

        ttk.Label(form_frame, text="Nama Proyek:", font=('Helvetica', 11)).grid(row=0, column=0, sticky='w', pady=5)
        self.name_entry = ttk.Entry(form_frame, width=30)
        self.name_entry.grid(row=0, column=1, pady=5)

        ttk.Label(form_frame, text="Deskripsi:", font=('Helvetica', 11)).grid(row=1, column=0, sticky='w', pady=5)
        self.desc_entry = ttk.Entry(form_frame, width=50)
        self.desc_entry.grid(row=1, column=1, columnspan=3, sticky='w', pady=5)

        ttk.Label(form_frame, text="Tanggal Tenggat (dd-mm-yyyy):", font=('Helvetica', 11)).grid(row=0, column=2, sticky='w', pady=5, padx=(20, 0))
        self.date_entry = ttk.Entry(form_frame, width=15)
        self.date_entry.grid(row=0, column=3, pady=5)

        ttk.Label(form_frame, text="Waktu Tenggat (HH:MM, 24h):", font=('Helvetica', 11)).grid(row=1, column=2, sticky='w', pady=5, padx=(20, 0))
        self.time_entry = ttk.Entry(form_frame, width=15)
        self.time_entry.grid(row=1, column=3, pady=5)

        ttk.Label(form_frame, text="Status:", font=('Helvetica', 11)).grid(row=0, column=4, sticky='w', pady=5, padx=(20, 0))
        self.status_combo = ttk.Combobox(form_frame, values=["Belum Dimulai", "Berjalan", "Selesai"], width=15, state='readonly')
        self.status_combo.current(0)
        self.status_combo.grid(row=0, column=5, pady=5)

        add_button = ttk.Button(form_frame,
                                text="Tambah Proyek",
                                command=self.add_project)
        add_button.grid(row=1, column=5, pady=10)

        search_frame = ttk.Frame(self.main_frame, padding=10)
        search_frame.pack(fill='x', padx=20)

        ttk.Label(search_frame, text="Cari Proyek (Nama):", font=('Helvetica', 11)).pack(side='left')
        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        self.search_entry.pack(side='left', padx=5)
        ttk.Button(search_frame, text="Cari", command=self.search_project).pack(side='left', padx=5)
        ttk.Button(search_frame, text="Tampilkan Semua", command=self.show_all_projects).pack(side='left')

        columns = ("Nama Proyek", "Deskripsi", "Tanggal Tenggat", "Hitung Mundur", "Status")
        self.tree = ttk.Treeview(self.main_frame, columns=columns, show='headings', selectmode='browse')
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor='center')
        self.tree.pack(fill='both', expand=True, padx=20, pady=10)

        for status, color in self.STATUS_COLORS.items():
            self.tree.tag_configure(status, background=color)

        del_button = ttk.Button(self.main_frame,
                                text="Hapus Proyek Terpilih",
                                command=self.delete_selected_project)
        del_button.pack(pady=10)
        del_button.pack(pady=10)

        legend_frame = ttk.Frame(self.main_frame, padding=10)
        legend_frame.pack(pady=10, padx=20, anchor='w')

        for status, color in self.STATUS_COLORS.items():
            color_box = tk.Label(legend_frame, background=color, width=3, height=1)
            color_box.pack(side='left', padx=(0, 5))
            status_label = ttk.Label(legend_frame, text=status, font=('Helvetica', 10))
            status_label.pack(side='left', padx=(0, 15))
        
        self.update_countdowns()

    def show_main_app(self):
        self.cover_frame.pack_forget()
        self.main_frame.pack(fill='both', expand=True)

    def add_project(self):
        name = self.name_entry.get().strip()
        desc = self.desc_entry.get().strip()
        date_ = self.date_entry.get().strip()
        time_ = self.time_entry.get().strip()
        status = self.status_combo.get()

        if not name or not desc or not date_ or not time_:
            messagebox.showwarning("Input error", "Semua field harus diisi!")
            return

        try:
            datetime.strptime(date_, "%d-%m-%Y")
        except:
            messagebox.showwarning("Format tanggal salah", "Gunakan dd-mm-yyyy")
            return

        try:
            datetime.strptime(time_, "%H:%M")
        except:
            messagebox.showwarning("Format waktu salah", "Gunakan HH:MM format 24 jam")
            return

        proj = Project(name, desc, date_, time_, status)
        self.projects.append(proj)
        self.show_all_projects()
        self.clear_entries()

    def clear_entries(self):
        self.name_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)
        self.time_entry.delete(0, tk.END)

    def show_all_projects(self):
        self.tree.delete(*self.tree.get_children())
        for proj in self.projects:
            remaining = proj.remaining_time()
            self.tree.insert(
                "", "end",
                values=(proj.name, proj.desc, f"{proj.deadline_date} {proj.deadline_time}", remaining, proj.status),
                tags=(proj.status,)
            )

    def search_project(self):
        keyword = self.search_var.get().lower()
        self.tree.delete(*self.tree.get_children())
        filtered = [p for p in self.projects if keyword in p.name.lower()]
        for proj in filtered:
            remaining = proj.remaining_time()
            self.tree.insert(
                "", "end",
                values=(proj.name, proj.desc, f"{proj.deadline_date} {proj.deadline_time}", remaining, proj.status),
                tags=(proj.status,)
            )
        if not filtered:
            messagebox.showinfo("Hasil Pencarian", "Proyek tidak ditemukan.")

    def delete_selected_project(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Pilih Proyek", "Pilih proyek untuk dihapus")
            return
        item = selected[0]
        values = self.tree.item(item, "values")
        for i, proj in enumerate(self.projects):
            if (proj.name, proj.desc, f"{proj.deadline_date} {proj.deadline_time}", proj.status) == (
                    values[0], values[1], values[2], values[4]):
                del self.projects[i]
                break
        self.tree.delete(item)
        self.show_all_projects()

    def update_countdowns(self):
        for i, proj in enumerate(self.projects):
            item_id = self.tree.get_children()[i] if i < len(self.tree.get_children()) else None
            if item_id:
                remaining = proj.remaining_time()
                vals = self.tree.item(item_id, "values")
                new_vals = (vals[0], vals[1], vals[2], remaining, vals[4])
                self.tree.item(item_id, values=new_vals)
        self.root.after(1000, self.update_countdowns)


if __name__ == "__main__":
    root = tk.Tk()
    app = ProjectManagerApp(root)
    root.mainloop()