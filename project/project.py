import tkinter as tk

# สร้าง Ui
major_keys = {
    "C": {
        "notes": ["C", "D", "E", "F", "G", "A", "B"],
        "chords": ["C", "Dm", "Em", "F", "G", "Am", "Bdim"],
    },
    "G": {
        "notes": ["G", "A", "B", "C", "D", "E", "F#"],
        "chords": ["G", "Am", "Bm", "C", "D", "Em", "F#dim"],
    },
    "D": {
        "notes": ["D", "E", "F#", "G", "A", "B", "C#"],
        "chords": ["D", "Em", "F#m", "G", "A", "Bm", "C#dim"],
    },
    "A": {
        "notes": ["A", "B", "C#", "D", "E", "F#", "G#"],
        "chords": ["A", "Bm", "C#m", "D", "E", "F#m", "G#dim"],
    },
    "E": {
        "notes": ["E", "F#", "G#", "A", "B", "C#", "D#"],
        "chords": ["E", "F#m", "G#m", "A", "B", "C#m", "D#dim"],
    },
    "B": {
        "notes": ["B", "C#", "D#", "E", "F#", "G#", "A#"],
        "chords": ["B", "C#m", "D#m", "E", "F#", "G#m", "A#dim"],
    },
    "F": {
        "notes": ["F", "G", "A", "Bb", "C", "D", "E"],
        "chords": ["F", "Gm", "Am", "Bb", "C", "Dm", "Edim"],
    },
}

minor_keys = {
    "Am": {
        "notes": ["A", "B", "C", "D", "E", "F", "G"],
        "chords": ["Am", "Bdim", "C", "Dm", "Em", "F", "G"],
    },
    "Em": {
        "notes": ["E", "F#", "G", "A", "B", "C", "D"],
        "chords": ["Em", "F#dim", "G", "Am", "Bm", "C", "D"],
    },
    "Bm": {
        "notes": ["B", "C#", "D", "E", "F#", "G", "A"],
        "chords": ["Bm", "C#dim", "D", "Em", "F#m", "G", "A"],
    },
    "F#m": {
        "notes": ["F#", "G#", "A", "B", "C#", "D", "E"],
        "chords": ["F#m", "G#dim", "A", "Bm", "C#m", "D", "E"],
    },
    "C#m": {
        "notes": ["C#", "D#", "E", "F#", "G#", "A", "B"],
        "chords": ["C#m", "D#dim", "E", "F#m", "G#m", "A", "B"],
    },
    "G#m": {
        "notes": ["G#", "A#", "B", "C#", "D#", "E", "F#"],
        "chords": ["G#m", "A#dim", "B", "C#m", "D#m", "E", "F#"],
    },
    "Dm": {
        "notes": ["D", "E", "F", "G", "A", "Bb", "C"],
        "chords": ["Dm", "Edim", "F", "Gm", "Am", "Bb", "C"],
    },
    "Gm": {
        "notes": ["G", "A", "Bb", "C", "D", "Eb", "F"],
        "chords": ["Gm", "Adim", "Bb", "Cm", "Dm", "Eb", "F"],
    },
    "Cm": {
        "notes": ["C", "D", "Eb", "F", "G", "Ab", "Bb"],
        "chords": ["Cm", "Ddim", "Eb", "Fm", "Gm", "Ab", "Bb"],
    },
    "Fm": {
        "notes": ["F", "G", "Ab", "Bb", "C", "Db", "Eb"],
        "chords": ["Fm", "Gdim", "Ab", "Bbm", "Cm", "Db", "Eb"],
    },
}


def show_output():

    key = key_input.get().strip()

    if key in major_keys:
        data = major_keys[key]

    elif key in minor_keys:
        data = minor_keys[key]

    else:
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, "❌ ไม่พบคีย์")
        output_text.tag_add("center", "1.0", "end")
        return

    output = f"🎵 คีย์ {key} 🎵\n\n"

    output += "🎶 โน้ตในคีย์ 🎶\n"
    for note in data["notes"]:
        output += note + " "

    output += "\n\n🎸 คอร์ดในคีย์ 🎸\n"
    for chord in data["chords"]:
        output += chord + "\n"

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, output)
    output_text.tag_add("center", "1.0", "end")

window = tk.Tk()
window.title("🎵 น้องบาสมิวสิคเรดิโอ 🎵")
window.geometry("600x500")
window.configure(bg="#1E1E1E")

title_label = tk.Label(
    window,
    text="🎵 กรอกคีย์เลยหัว 🎵",
    font=("Arial", 22, "bold"),
    bg="#1E1E1E",
    fg="white"
)
title_label.pack(pady=20)

key_input = tk.Entry(
    window,
    font=("Arial", 14),
    justify="center",
    width=20
)
key_input.pack(pady=10)

go_button = tk.Button(
    window,
    text="🔍 ค้นหา",
    font=("Arial", 12, "bold"),
    bg="#007ACC",
    fg="white",
    padx=20,
    pady=5,
    command=show_output
)
go_button.pack(pady=10)

output_text = tk.Text(
    window,
    width=50,
    height=15,
    font=("Consolas", 12),
    bg="#252526",
    fg="white",
    bd=0
)

output_text.pack(pady=20)

output_text.tag_configure(
    "center",
    justify="center"
)

window.mainloop()
