import tkinter as tk
from tkinter import messagebox, ttk

from data import load_items
from algorithm import solve_bounded_knapsack


class KnapsackGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Knapsack Problem Solver")
        self.root.geometry("1000x720")
        self.root.resizable(True, True)
        self.root.configure(bg="#0F172A")

        self.products = []
        self.product_rows = []

        self.create_widgets()

    def create_widgets(self):
        title = tk.Label(
            self.root,
            text="Knapsack Problem Solver",
            font=("Times New Roman", 24, "bold"),
            bg="#0F172A",
            fg="#F9FAFB"
        )
        title.pack(pady=18)

        top_frame = tk.Frame(self.root, bg="#0F172A", relief="raised", bd=2)
        top_frame.pack(pady=10)

        tk.Label(
            top_frame,
            text="Bütçe:",
            font=("Times New Roman", 14, "bold"),
            bg="#14B8A6",
            fg="#F9FAFB",
            padx=8,
            pady=6
        ).pack(side="left", padx=10, pady=10)

        self.budget_entry = tk.Entry(
            top_frame,
            font=("Times New Roman", 14),
            width=15,
            bg="#E6FFFA",
            fg="#065F46"
        )
        self.budget_entry.pack(side="left", padx=10)

        tk.Button(
            top_frame,
            text="Ürünleri Yükle",
            command=self.load_products,
            bg="#3B82F6",
            fg="white",
            font=("Times New Roman", 12, "bold"),
            padx=18,
            pady=7
        ).pack(side="left", padx=10)

        tk.Button(
            top_frame,
            text="Hesapla",
            command=self.calculate,
            bg="#F59E0B",
            fg="white",
            font=("Times New Roman", 12, "bold"),
            padx=22,
            pady=7
        ).pack(side="left", padx=10)

        tk.Button(
            top_frame,
            text="Temizle",
            command=self.clear_all,
            bg="#EF4444",
            fg="white",
            font=("Times New Roman", 12, "bold"),
            padx=22,
            pady=7
        ).pack(side="left", padx=10)

        list_frame = tk.LabelFrame(
            self.root,
            text="Ürünler",
            font=("Times New Roman", 15, "bold"),
            bg="#1E293B",
            fg="#F9FAFB",
            padx=15,
            pady=15
        )
        list_frame.pack(pady=18, padx=25, fill="both", expand=True)

        header = tk.Frame(list_frame, bg="#1E293B")
        header.pack(fill="x", padx=10, pady=(0, 8))

        self.column_widths = {
            "select": 8,
            "name": 22,
            "price": 14,
            "quantity": 24,
            "importance": 22
        }

        headers = [
            ("Seç", "select"),
            ("Ürün", "name"),
            ("Fiyat", "price"),
            ("Alınmak İstenen Adet", "quantity"),
            ("Önem Puanı (1-10)", "importance")
        ]

        for index, (text, key) in enumerate(headers):
            anchor_type = "w" if text == "Ürün" else "center"

            tk.Label(
                header,
                text=text,
                width=self.column_widths[key],
                anchor=anchor_type,
                font=("Times New Roman", 12, "bold"),
                bg="#1E293B",
                fg="#F9FAFB"
            ).grid(row=0, column=index, padx=6)

        self.canvas = tk.Canvas(list_frame, bg="#1E293B", highlightthickness=0)
        self.scrollbar = tk.Scrollbar(list_frame, orient="vertical", command=self.canvas.yview)
        self.products_frame = tk.Frame(self.canvas, bg="#1E293B")

        self.products_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.products_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        self.info_label = tk.Label(
            self.root,
            text="Ürünleri yükleyip bütçe girerek en iyi seçimi hesaplayabilirsiniz.",
            font=("Times New Roman", 12),
            bg="#0F172A",
            fg="#CBD5E1"
        )
        self.info_label.pack(pady=10)

    def load_products(self):
        try:
            self.products = load_items("items.csv")
        except Exception as e:
            messagebox.showerror("Hata", f"Ürünler yüklenemedi:\n{e}")
            return

        for widget in self.products_frame.winfo_children():
            widget.destroy()

        self.product_rows.clear()

        for product in self.products:
            row = tk.Frame(self.products_frame, bg="#1E293B")
            row.pack(fill="x", pady=5, padx=10)

            selected_var = tk.IntVar(value=0)

            check = ttk.Checkbutton(
                row,
                variable=selected_var,
                onvalue=1,
                offvalue=0
            )
            check.grid(row=0, column=0, padx=22)

            tk.Label(
                row,
                text=product["name"],
                width=self.column_widths["name"],
                anchor="w",
                bg="#1E293B",
                fg="#F9FAFB",
                font=("Times New Roman", 12)
            ).grid(row=0, column=1, padx=6)

            tk.Label(
                row,
                text=f"{product['price']} TL",
                width=self.column_widths["price"],
                anchor="center",
                bg="#1E293B",
                fg="#F9FAFB",
                font=("Times New Roman", 12)
            ).grid(row=0, column=2, padx=6)

            quantity_spinbox = tk.Spinbox(
                row,
                from_=1,
                to=99,
                width=8,
                font=("Times New Roman", 12)
            )
            quantity_spinbox.grid(row=0, column=3, padx=55)

            importance_entry = tk.Entry(
                row,
                width=10,
                font=("Times New Roman", 12),
                bg="#E6FFFA",
                fg="#065F46"
            )
            importance_entry.insert(0, "5")
            importance_entry.grid(row=0, column=4, padx=55)

            self.product_rows.append({
                "selected": selected_var,
                "name": product["name"],
                "price": product["price"],
                "quantity_input": quantity_spinbox,
                "importance_input": importance_entry
            })

        self.info_label.config(text=f"{len(self.products)} ürün başarıyla yüklendi.")

    def calculate(self):
        try:
            budget = int(float(self.budget_entry.get()))
            if budget <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Hata", "Geçerli bir bütçe giriniz.")
            return

        selected_products = []

        for row in self.product_rows:
            if row["selected"].get() == 1:
                try:
                    quantity = int(row["quantity_input"].get())
                    importance = int(row["importance_input"].get())

                    if quantity <= 0:
                        raise ValueError

                    if importance < 1 or importance > 10:
                        raise ValueError

                    selected_products.append({
                        "name": row["name"],
                        "price": row["price"],
                        "quantity": quantity,
                        "importance": importance
                    })

                except ValueError:
                    messagebox.showerror(
                        "Hata",
                        "Adet geçerli olmalı, önem puanı 1-10 arasında olmalıdır."
                    )
                    return

        if not selected_products:
            messagebox.showerror("Hata", "En az bir ürün seçmelisiniz.")
            return

        result = solve_bounded_knapsack(selected_products, budget)
        self.show_result_popup(result, budget)

    def show_result_popup(self, result, budget):
        popup = tk.Toplevel(self.root)
        popup.title("En İyi Sonuç")
        popup.geometry("620x460")
        popup.configure(bg="#0F172A")
        popup.resizable(False, False)
        popup.transient(self.root)
        popup.grab_set()

        tk.Label(
            popup,
            text="En İyi Seçim Sonucu",
            font=("Times New Roman", 20, "bold"),
            bg="#0F172A",
            fg="#10B981"
        ).pack(pady=15)

        text = tk.Text(
            popup,
            height=18,
            width=70,
            font=("Times New Roman", 12),
            bg="#E6FFFA",
            fg="#065F46",
            wrap="word"
        )
        text.pack(padx=20, pady=10)

        if not result["selected_items"]:
            text.insert(tk.END, "Bütçeye uygun ürün bulunamadı.")
        else:
            text.insert(tk.END, "EN İYİ SEÇİM BULUNDU\n")
            text.insert(tk.END, "=" * 50 + "\n\n")

            for item in result["selected_items"]:
                total = item["price"] * item["quantity"]
                text.insert(
                    tk.END,
                    f"{item['name']} | Adet: {item['quantity']} | "
                    f"Birim Fiyat: {item['price']} TL | "
                    f"Toplam: {total} TL | "
                    f"Önem: {item['importance']}\n"
                )

            text.insert(tk.END, "\n" + "-" * 50 + "\n")
            text.insert(tk.END, f"Bütçe: {budget} TL\n")
            text.insert(tk.END, f"Toplam Maliyet: {result['total_cost']} TL\n")
            text.insert(tk.END, f"Kalan Bütçe: {result['remaining_budget']} TL\n")
            text.insert(tk.END, f"Toplam Önem Puanı: {result['total_importance']}\n")

        text.config(state="disabled")

        tk.Button(
            popup,
            text="Kapat",
            command=popup.destroy,
            bg="#6B7280",
            fg="white",
            font=("Times New Roman", 12, "bold"),
            padx=25,
            pady=6
        ).pack(pady=10)

    def clear_all(self):
        self.budget_entry.delete(0, tk.END)

        for row in self.product_rows:
            row["selected"].set(0)

            row["quantity_input"].delete(0, tk.END)
            row["quantity_input"].insert(0, "1")

            row["importance_input"].delete(0, tk.END)
            row["importance_input"].insert(0, "5")

        self.info_label.config(text="Seçimler temizlendi.")


def main():
    root = tk.Tk()
    app = KnapsackGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()