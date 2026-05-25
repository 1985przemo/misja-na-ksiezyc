import math
import random
import turtle
import os

class SpaceSimulation:
    def __init__(self, name, start_x, start_y, start_angle, start_fuel, world_size):
        self.name = name
        self.x = float(start_x)
        self.y = float(start_y)
        self.angle = float(start_angle) % 360
        self.fuel = float(start_fuel)
        self.world_size = float(world_size)
        self.init_x, self.init_y, self.init_angle, self.init_fuel = self.x, self.y, self.angle, self.fuel
        self.step_count = 0
        self.visited_elements = []
        self.end_reason = ""
        self.success = False
        self.target_x = round(random.uniform(-world_size + 40, world_size - 40), 1)
        self.target_y = round(random.uniform(-world_size + 40, world_size - 40), 1)
        self.screen = None
        self.t = None
        self.setup_turtle()

    def update_rocket_shape(self):
        """Wybiera odpowiedni plik GIF rakiety w zależności od aktualnego kąta."""
        if not self.t:
            return
            
        # Sprawdzamy, do którego z 4 głównych kierunków jest najbliżej
        deg = self.angle
        if (deg >= 315 or deg < 45) and os.path.exists("rakieta_0.gif"):
            self.t.shape("rakieta_0.gif")
        elif (45 <= deg < 135) and os.path.exists("rakieta_90.gif"):
            self.t.shape("rakieta_90.gif")
        elif (135 <= deg < 225) and os.path.exists("rakieta_180.gif"):
            self.t.shape("rakieta_180.gif")
        elif (225 <= deg < 315) and os.path.exists("rakieta_270.gif"):
            self.t.shape("rakieta_270.gif")
        else:
            self.t.shape("triangle") # Awaryjny kształt

    def setup_turtle(self):
        try:
            self.screen = turtle.Screen()
            self.screen.setup(width=600, height=600)
            self.screen.title(f"Misja Kosmiczna Rakiety - {self.name}")
            self.screen.bgcolor("#0b0b14")
            
            # Rejestracja kształtów planet i 4 wersji rakiety
            earth_img = "ziemia.gif"
            moon_img = "ksiezyc.gif"
            rocket_images = ["rakieta_0.gif", "rakieta_90.gif", "rakieta_180.gif", "rakieta_270.gif"]
            
            if os.path.exists(earth_img): self.screen.register_shape(earth_img)
            if os.path.exists(moon_img): self.screen.register_shape(moon_img)
            for img in rocket_images:
                if os.path.exists(img): self.screen.register_shape(img)
            
            # Rysowanie otoczenia
            env_t = turtle.Turtle()
            env_t.speed(0)
            env_t.hideturtle()
            
            # Granice
            env_t.penup()
            env_t.goto(-self.world_size, -self.world_size)
            env_t.pendown()
            env_t.color("#ff5555")
            env_t.pensize(2)
            for _ in range(4):
                env_t.forward(self.world_size * 2)
                env_t.left(90)
            
            # Ziemia
            env_t.penup()
            env_t.goto(self.x, self.y)
            if os.path.exists(earth_img):
                env_t.shape(earth_img)
                env_t.stamp()
            else:
                env_t.dot(20, "#4444ff")
                
            # Księżyc
            env_t.goto(self.target_x, self.target_y)
            if os.path.exists(moon_img):
                env_t.shape(moon_img)
                env_t.stamp()
            else:
                env_t.dot(25, "#aaaaaa")

            # Inicjalizacja Rakiety
            self.t = turtle.Turtle()
            self.t.speed(0)
            self.t.penup()
            self.t.goto(self.x, self.y)
            self.t.pendown()
            self.t.color("#55ffff")
            self.t.pensize(3)
            
            self.update_rocket_shape()
            self.t.setheading(self.angle)
            self.t.speed(3)
        except:
            pass

    def move_forward(self, distance):
        self.step_count += 1
        old_x, old_y, old_fuel = self.x, self.y, self.fuel
        fuel_cost = round(2.0 + (distance * 0.5), 1)
        self.fuel -= fuel_cost
        radians = math.radians(self.angle)
        self.x = round(self.x + distance * math.cos(radians), 1)
        self.y = round(self.y + distance * math.sin(radians), 1)
        if self.t:
            try: self.t.goto(self.x, self.y)
            except: pass
        
        element_msg = "Przestrzeń kosmiczna jest spokojna."
        if random.random() < 0.15:
            el = random.choice(["Anomalia", "Meteoroidy"])
            if el == "Anomalia":
                self.fuel += 20
                self.visited_elements.append("Anomalia Energetyczna")
                element_msg = "🌟 Wleciałeś w anomalię energetyczną! Pochłonięto +20 paliwa."
            else:
                self.fuel -= 15
                self.visited_elements.append("Pas Meteoroidów")
                element_msg = "☄️ Przejazd przez pas meteoroidów uszkodził poszycie! Strata -15 paliwa."

        event_msg = ""
        if random.random() < 0.10:
            self.fuel -= 10
            event_msg = "⚠️ ZDARZENIE LOSOWE: Rozbłysk słoneczny zakłócił systemy zasilania (-10 paliwa)!"

        print(f"\n--- KROK MANEWRU: {self.step_count} ---")
        print(f"Pozycja: ({old_x}, {old_y}) -> ({self.x}, {self.y})")
        print(f"Paliwo rakietowe: {old_fuel} -> {self.fuel}")
        print(f"Otoczenie: {element_msg}")
        if event_msg: print(event_msg)

    def change_angle(self, new_angle):
        self.step_count += 1
        print(f"\n--- KROK MANEWRU: {self.step_count} ---")
        print(f"Korekta trajektorii. Zmiana kąta na: {new_angle}°")
        self.angle = new_angle % 360
        if self.t:
            try: 
                self.t.setheading(self.angle)
                self.update_rocket_shape() # Dynamiczna podmiana grafiki po obrocie
            except: 
                pass

    def check_end(self):
        dist = math.sqrt((self.x - self.target_x)**2 + (self.y - self.target_y)**2)
        if dist <= 20.0:
            self.end_reason = "Sukces! Rakieta pomyślnie weszła na orbitę i wylądowała na Księżycu!"
            self.success = True
            return True
        elif self.fuel <= 0:
            self.end_reason = "Porażka. Wypalono całe paliwo rakietowe w próżni!"
            return True
        elif abs(self.x) > self.world_size or abs(self.y) > self.world_size:
            self.end_reason = "Porażka. Rakieta opuściła wyznaczony sektor i dryfuje w głębokim kosmosie!"
            return True
        elif self.step_count >= 30:
            self.end_reason = "Koniec misji. Przekroczono limit 30 turo-manewrów. Systemy podtrzymywania życia zawiodły."
            return True
        return False

    def print_report(self):
        print("\n" + "="*40)
        print("       RAPORT KOŃCOWY MISJI KOSMICZNEJ")
        print("="*40)
        print(f" Nazwa rakiety:  {self.name}")
        print(f" Wynik misji:    {'SUKCES (LĄDOWANIE)' if self.success else 'PORAŻKA (ZAGUBIENIE)'}")
        print(f" Pozycja końca:  (X: {self.x}, Y: {self.y})")
        print(f" Liczba manewrów:{self.step_count}")
        print(f" Zapas paliwa:   {max(0.0, self.fuel)} jedn.")
        print(f" Powód końca:    {self.end_reason}")
        print("="*40 + "\n")

    def close_window(self):
        if self.screen:
            try:
                turtle.resetscreen()
                turtle.clearscreen()
            except:
                pass

def get_input(prompt, default):
    val = input(prompt).strip()
    if not val: return default
    try: return float(val) if isinstance(default, float) else val
    except: return default

def main():
    while True:
        print("\n=== INTERAKTYWNY SYMULATOR LOTU RAKIETY ===")
        name = input("Podaj nazwę Twojej rakiety kosmicznej (np. Apollo-11): ").strip() or "Saturn-V"
        size = get_input("Zasięg sektora kosmicznego (np. 200): ", 200.0)
        x = get_input("Start X (Ziemia): ", 0.0)
        y = get_input("Start Y (Ziemia): ", 0.0)
        angle = get_input("Kąt startowy trajektorii (0-359): ", 45.0)
        fuel = get_input("Początkowe paliwo rakietowe (np. 120): ", 120.0)

        sim = SpaceSimulation(name, x, y, angle, fuel, size)
        
        while not sim.check_end():
            print(f"\n[Księżyc znajduje się na pozycji: ({sim.target_x}, {sim.target_y})]")
            print("1 - Uruchom silniki (Ruch naprzód) | 2 - Korekta kursu (Obrót) | 3 - Przerwij misję")
            akcja = input("Wybór: ").strip()
            if akcja == "1":
                dystans = get_input("Dystans lotu (np. 30): ", 30.0)
                sim.move_forward(dystans)
            elif akcja == "2":
                nowy_kat = get_input("Nowy kąt trajektorii (0-359): ", 0.0)
                sim.change_angle(nowy_kat)
            elif akcja == "3":
                sim.end_reason = "Misja przerwana ręcznie przez centrum kontroli lotów."
                break
            else:
                print("Niepoprawny kod manewru.")

        sim.check_end()
        sim.print_report()
        
        if input("Czy chcesz rozpocząć nową misję kosmiczną? (tak/nie): ").strip().lower() != 'tak':
            try: turtle.bye()
            except: pass
            break
        
        sim.close_window()

if __name__ == "__main__":
    main()
