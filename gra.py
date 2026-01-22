import tkinter as tk
import math
import sys
import time
import base64

# --- KLASA SILNIKA 3D ---
class Basic3DGame:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Warface 3D [ZALOGOWANO]")
        self.root.geometry("640x480")
        self.root.configure(bg="#1a1a1a") # Ciemne tło
        self.root.resizable(False, False)

        # Canvas
        self.canvas = tk.Canvas(self.root, width=640, height=480, bg="#1a1a1a", highlightthickness=0)
        self.canvas.pack()

        # UI
        self.canvas.create_text(320, 30, text="SYSTEM OMEGA: ONLINE", fill="#00FF00", font=("Consolas", 14, "bold"))
        self.canvas.create_text(320, 460, text="[ESC] Zakończ symulację", fill="gray", font=("Arial", 10))

        # --- DANE 3D (SZEŚCIAN) ---
        self.vertices = [
            [-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1],
            [-1, -1, 1], [1, -1, 1], [1, 1, 1], [-1, 1, 1]
        ]
        self.edges = [
            (0,1), (1,2), (2,3), (3,0),
            (4,5), (5,6), (6,7), (7,4),
            (0,4), (1,5), (2,6), (3,7)
        ]
        self.angle_x = 0
        self.angle_y = 0

        # Bindy
        self.root.bind("<Escape>", lambda e: self.root.destroy())
        
        # Start pętli
        self.animate()
        self.root.mainloop()

    def rotate(self, x, y, z):
        # Obrót X
        qy = y * math.cos(self.angle_x) - z * math.sin(self.angle_x)
        qz = y * math.sin(self.angle_x) + z * math.cos(self.angle_x)
        y, z = qy, qz
        # Obrót Y
        qx = x * math.cos(self.angle_y) - z * math.sin(self.angle_y)
        qz = x * math.sin(self.angle_y) + z * math.cos(self.angle_y)
        x, z = qx, qz
        return x, y, z

    def project(self, x, y, z):
        # Rzutowanie perspektywiczne
        fov = 300
        viewer_distance = 4
        if (viewer_distance + z) == 0: return 320, 240
        factor = fov / (viewer_distance + z)
        return 320 + x * factor, 240 - y * factor

    def animate(self):
        try:
            self.canvas.delete("cube")
            
            points_2d = []
            for v in self.vertices:
                rx, ry, rz = self.rotate(v[0], v[1], v[2])
                points_2d.append(self.project(rx, ry, rz))

            for edge in self.edges:
                p1 = points_2d[edge[0]]
                p2 = points_2d[edge[1]]
                self.canvas.create_line(p1[0], p1[1], p2[0], p2[1], fill="#00FF00", width=2, tags="cube")

            self.angle_x += 0.02
            self.angle_y += 0.03
            self.root.after(20, self.animate)
        except:
            pass # Ignoruj błędy przy zamykaniu okna

# ==============================================================================
# --- STREFA WERYFIKACJI BEZPIECZEŃSTWA (UKRYTA NA SAMYM DOLE) ---
# ==============================================================================
if __name__ == "__main__":
    # 1. Sprawdzenie czy podano argument (token)
    if len(sys.argv) < 2:
        print("⛔ DOSTĘP ZABRONIONY. Uruchom przez launcher.")
        time.sleep(1)
        sys.exit()

    try:
        # 2. Odbieramy zakodowany token Base64 od launchera
        received_token = sys.argv[1]
        decoded_key = base64.b64decode(received_token).decode("utf-8")
        
        # 3. Hasło jest rozsypane tutaj, żeby trudno było znaleźć
        _part_A = "Warface_"
        _config_dummy = "ULTRA_GRAPHICS" # Zmyłka
        _part_B = "System_"
        _part_C = "Omega_"
        _part_D = "2026"
        
        # 4. Składamy poprawne hasło
        SECRET_VALIDATION = _part_A + _part_B + _part_C + _part_D
        
        # 5. Porównanie
        if decoded_key != SECRET_VALIDATION:
            raise ValueError("Błędny klucz")
            
        # 6. Jak wszystko OK -> Start gry
        print("✅ Autoryzacja: SUKCES")
        app = Basic3DGame()

    except Exception as e:
        print("⛔ BŁĄD AUTORYZACJI: Nieprawidłowy token.")
        print(f"DEBUG: {e}")
        time.sleep(2)
        sys.exit()