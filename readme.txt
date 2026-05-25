Interaktywny Symulator Lotu Rakiety Kosmicznej

Opis Projektu
Projekt stanowi zaawansowany, obiektowy symulator lotu rakiety kosmicznej poruszającej się w dwuwymiarowym sektorze galaktyki. Misją gracza jest bezpieczne przeprowadzenie rakiety z planety Ziemia(punkt startowy) i wylądowanie na powierzchni Księżyca (losowo generowany cel podróży). 

Program łączy interfejs tekstowy w terminalu (gdzie podejmowane są decyzje, zarządzane są zasoby i wyświetlane komunikaty) z prostą, dynamiczną wizualizacją graficzną w oknie Turtle Tematyka programu została w pełni dostosowana do motywu eksploracji kosmicznej.


 Wymagania Techniczne i Systemowe
Wersja Pythona: Python 3.11 lub nowszy 
Biblioteki: Program korzysta wyłącznie z wbudowanej biblioteki standardowej Pythona (`math`, `random`, `turtle`, `os`). Nie jest wymagana instalacja żadnych dodatkowych pakietów za pomocą `pip`** [README.md].
Pliki graficzne: Aby gra wyświetlała pełną grafikę, w folderze głównym z programem powinny znajdować się następujące pliki w formacie .gif:
ziemia.gif` (ikona bazy startowej)
ksiezyc.gif` (ikona celu podróży)
rakieta_0.gif` (rakieta skierowana w prawo / 0°)
rakieta_90.gif` (rakieta skierowana w górę / 90°)
rakieta_180.gif` (rakieta skierowana w lewo / 180°)
rakieta_270.gif` (rakieta skierowana w dół / 270°)
W przypadku braku plików graficznych program automatycznie przełączy się w bezpieczny tryb tekstowo-wektorowy (wykorzysta wbudowane kształty geometryczne oraz kropki, dzięki czemu nie ulegnie awarii).


Instrukcja Uruchomienia

System Windows
1. Umieść plik `main.py` oraz wszystkie pliki `.gif` w jednym folderze (np. na Pulpicie).
2. Otwórz ten folder w Eksploratorze plików.
3. Kliknij lewym przyciskiem myszy na pasek adresu na samej górze okna (tam, gdzie wpisana jest ścieżka folderu).
4. Wpisz trzy litery: cmd i naciśnij Enter. Otworzy się czarne okno Wiersza polecenia.
5. Wpisz następujące polecenie i zatwierdź klawiszem Enter:

   python main.py


System macOS
1. Otwórz systemowy program Terminal (znajdziesz go w Spotlight: `Cmd + Spacja` -> wpisz "Terminal").
2. Wpisz polecenie `cd ` (ze spacją na końcu).
3. Przeciągnij folder z grą z programu Finder i upuść go w oknie Terminala, aby automatycznie wkleić ścieżkę. Naciśnij Enter.
4. Wpisz polecenie i naciśnij Enter:

   python3 main.py



Podręcznik Gracza – Jak Grać

Krok 1: Konfiguracja Misji (Parametry Początkowe)
Zaraz po uruchomieniu, system kontroli lotów poprosi Cię o wprowadzenie parametrów misji. Możesz wpisać własne wartości lub po prostu nacisnąć Enter, aby zaakceptować bezpieczne wartości domyślne:
Nazwa rakiety: Unikalna nazwa Twojego statku (np. Apollo-11, Saturn-V).
Zasięg sektora (Rozmiar świata): Określa granice mapy (np. wpisanie `200` stworzy bezpieczną przestrzeń kosmiczną od `-200` do `200` na osi X i Y).
Pozycja startowa X i Y: Współrzędne Ziemi. Najlepiej zostawić `0.0`, czyli środek układu.
Kąt startowy: Początkowy zwrot rakiety wyrażony w stopniach (0° = Wschód, 90° = Północ, 180° = Zachód, 270° = Południe).
oczątkowe paliwo: Twój najważniejszy zasób. Standardowo wynosi `120.0` jednostek.

Krok 2: Okno Wizualizacji (Turtle)
Po zatwierdzeniu danych otworzy się okno graficzne. Zobaczysz w nim:
Czerwoną ramkę: Granicę sektora kosmicznego. Wyjazd poza nią oznacza utratę łączności i porażkę.
Ziemię: Punkt startowy.
Księżyc: Twój cel podróży (wygenerowany losowo).
Rakietę: Twój statek, którego ikona zmienia się i obraca w zależności od wybranego kursu.

Sterowanie i Wybór Akcji (Rozgrywka Krok po Kroku)
W każdym kroku (turze) program wyświetla aktualną pozycję celu i pyta Cię o kolejny ruch. Wybierz jedną z trzech akcji:
1. Wybór `1` – Uruchom silniki (Ruch naprzód): Podajesz dystans, o jaki rakieta ma polecieć (np. `30`). Statek przemieści się w linii prostej zgodnie z aktualnym kątem. Ruch zużywa paliwo według wzoru: $2.0 + (dystans \times 0.5)$.
2. Wybór `2` – Korekta kursu (Obrót): Podajesz nowy absolutny kąt (od `0` do `359`). Rakieta natychmiast obróci się w oknie graficznym, zmieniając swoją grafikę na odpowiednią stronę świata. Ta akcja zużywa turę, ale nie kosztuje paliwa.
3. Wybór `3` – Przerwij misję: Natychmiastowe awaryjne zakończenie misji z poziomu kokpitu.



Mechanika Świata i Zdarzenia Losowe

Kosmos skrywa tajemnice i niebezpieczeństwa. Po wykonaniu każdego ruchu naprzód istnieje szansa na wywołanie zdarzeń wpływających na zasoby:

1. Elementy Świata (15% szans w każdej turze):
   🌟 Anomalia Energetyczna (Bonus): Rakieta wlatuje w obszar wysokiego naładowania i bezpiecznie pochłania dodatkową energię, zwiększając zapas paliwa o +20 jednostek.
   ☄️ Pas Meteoroidów (Przeszkoda): Statek zostaje zbombardowany przez drobne odłamki skalne. Poszycie zostaje uszkodzone, powodując gwałtowny wyciek paliwa o -15 jednostek.

2. Niezależne Zdarzenia Losowe (10% szans w każdej turze):
   ⚠️ Rozbłysk Słoneczny: Silne promieniowanie uderza w akumulatory statku. Systemy zasilania zostają tymczasowo zakłócone, co bezpowrotnie niszczy 10 jednostek paliwa.


Warunki Zakończenia i Wynik

Symulacja automatycznie dobiega końca, gdy zostanie spełniony co najmniej jeden z poniższych warunków:
1. Sukces (Lądowanie): Rakieta zbliży się do Księżyca na odległość mniejszą lub równą 20 jednostek.
2. Porażka (Brak Paliwa): Wskaźnik paliwa spadnie do lub poniżej zera. Rakieta zamarza w próżni.
3. Porażka (Głęboki Kosmos): Współrzędna X lub Y przekroczy ustaloną granicę sektora kosmicznego. Statek bezpowrotnie traci kontakt z bazą.
4. Porażka (Czas Misji): Wykonasz 30 kroków/manewrów. Systemy podtrzymywania życia załogi ulegają wyczerpaniu.

Raport Końcowy i Restart
Na koniec wyświetli się przejrzysty, sformatowany **Raport Końcowy**. Dowiesz się z niego, jaki dystans pokonałeś, ile paliwa zostało w zbiornikach oraz jaka była dokładna przyczyna zakończenia misji. 

Po przeczytaniu raportu program zapyta: Czy chcesz rozpocząć nową misję kosmiczną? (tak/nie). Jeśli wpiszesz `tak`, okno Turtle zostanie bezpiecznie wyczyszczone i będziesz mógł skonfigurować zupełnie nowy lot z nowymi parametrami
