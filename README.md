# porównanie_modeli_YOLO

## Cel projektu
Wytrenowanie dwóch modeli YOLO (YOLOv8n oraz YOLO11s) do rozpoznawania pojazdów na zajęciach, porównanie obu modeli oraz opisanie jak hiperparametry wpływają na trening tych modeli.

## Zbiór danych i trening
1. Trening ogólny - pojazdy cywilne:
   - do treningu został wykorzystany zbiór danych **VisDrone** (20% danych),
   - modele były trenowane tylko do rozpoznawania: samochodów, vanów, busów dostawczych, furgonetek, samochodów ciężarowych oraz autobusów - są to wybrane 4 kategorie [3, 4, 5, 8] z wszystkich dostępnych w zbiorze **VisDrone**,
   - klasy zostały scalone w jedną - single class,
   - dane zawierają zdjęcia różnych pojazdów z różnej wysokości, pod różnymi kątami oraz oświetleniem,
   - oba modele były trenowane na 12 epokach.
     
2. Dotrenowywanie - pojazdy wojskowe:
   - oba modele były dotrenowywane na zbiorze danych **military-vehicle-dataset-v1** (podzbiór 5% danych dla v8n, podzbiór 20% danych dla 11s) od Ultralytics,
   - modele były trenowane do rozpoznawania pojazdów wojskowych - klasa [0],
   - v8n był trenowany na 10 epokach, natomiast 11s na 20.

3. Wyeksportowanie modeli do TensorRT + optymalizacja
   - oba modele wyeksportowałam do TensorRT, żeby przyspieszyć ich działanie, ponieważ plik **.pt** zawiera dużo informacji potrzebnych tylko do trenowania modeli
   - zmniejszyłam precyzje z F32 do F16
   - połączyłam  warstwy (layer fusion)

## Porównanie modeli z dokumentacji Ultralytics
### YOLOv8n:

<img width="867" height="141" alt="obraz" src="https://github.com/user-attachments/assets/df76eaca-a871-42b8-be63-9b02c425f512" />

- mniejszy model - mniej parametrów

###### Przewidywania
- powinien być mniej dokładny, ale szybszy

### YOLO11s:

<img width="866" height="145" alt="obraz" src="https://github.com/user-attachments/assets/92791b14-b2d5-4379-bbd3-c12bf5027aa1" />

- większy model - więcej parametrów

###### Przewidywania
- powinien być wolniejszy, ale dokładniejszy

### Porównanie modeli na własnych danych uzyskanych podczas treningu - trening **VisDrone**
| Metryka | YOLOv8n | YOLO11s |
| :--- | :---: | :---: |
| Precision | 0.825 | 0.736 |
| Recall | 0.614 | 0.555 |
| mAP@0.5 | 0.712 | 0.614 |
| mAP@0.5:0.95 | 0.438 | 0.377 |

### Porównanie modeli na własnych danych uzyskanych podczas treningu - dotrenowanie na **military-vehicle-dataset-v1**
| Metryka | YOLOv8n | YOLO11s |
| :--- | :---: | :---: |
| Precision | 0.725 | 0.829 |
| Recall | 0.632 | 0.749 |
| mAP@0.5 | 0.678 | 0.817 |
| mAP@0.5:0.95 | 0.342 | 0.511 |

### Hiperparametry modeli - trening na **VisDrone**
| Hiperparametr | YOLOv8n | YOLO11s |
| :--- | :---: | :---: |
| epochs | 12 | 12 |
| imgsz | 640 | 736 |
| batch | 2 | 2 |
| lr0 | 0.01 | 0.01 |
| close_mosaic | 4 | 4 |
| architektura | yolov8n.pt | yolo11s.pt |

### Hiperparametry modeli - trening na **military-vehicle-dataset-v1**
| Hiperparametr | YOLOv8n | YOLO11s |
| :--- | :---: | :---: |
| epochs | 10 | 20 |
| imgsz | 640 | 736 |
| batch | 16 | 16 |
| lr0 | 0.01 | 0.001 |
| close_mosaic | 10 | 4 |
| architektura | yolov8n.pt | yolo11s.pt |

#### Liczba epok (epochs) (ile razy model przeszedł po danych i zmienił swoje wagi)
- zbyt mała liczba epok powoduje, że model jest niedouczony (underfitting), czyli wagi sieci nie zdążyły się jeszcze dobrze dopasować
- zbyt duża liczba epok powoduje, że model jest przeuczony (overfitting), czyli model za bardzo dopasował swoje wyniki do danych treningowych, zamiast znaleźć wzorce i nauczyć się ogólnej zasady wykrywania pojazdów

#### Rozdzielczość zdjęć wejściowych (imgsz)
- wyższa wartość - daje więcej szczegółów, przez co sieć lepiej uczy się małych i odległych obiektów, jednak zwiększa liczbę obliczeń, czas trwania epoki oraz zapotrzebowanie na pamięć RAM/VRAM
- niższa wartość - przyspiesza trening i zmniejsza zużycie pamięci, jednak model gorzej wykrywa detale

#### Rozmiar paczki (batch) (Liczba zdjęć przetwarzanych jednocześnie)
- większy batch - zmniejsza szum w aktualizacji wag i przyspiesza obliczenia na mocnych GPU, ale znacznie podnosi zużycie pamięci RAM/VRAM
- mniejszy batch - minimalizuje ryzyko przepełnienia pamięci, ale zwiększa szum w aktualizacji wag i wydłuża czas trwania epoki

#### Learning rate (lr0) - wielkość kroku jaki stawia model, gdy zmienia swoje wagi
- niższy - model precyzyjnie dostraja wagi, jest stabilniejszy i bezpieczny w dotrenowywaniu, ale uczy się wolniej
- wyższy - model na początku uczy się bardzo szybko, ale mocno zmienia swoje wagi przez co może przeskoczyć idealne rozwiązanie, a przy dotrenowywaniu może zniszczyć wiedzę, którą zdobył wcześniej

#### (close_mosaic) (technika **Mosaic** skleja 4 losowe zdjęcia w jedno, aby nauczyć model wykrywania obiektów w różnych skalach i kontekstach)
###### close_mosaic = 4 -> wyłącza Mosaic na ostatnie 4 epoki

#### Architektura modeli
- Wybór modelu to wybór hiperparametrów strukturalnych takich jak głębokości i szerokości sieci.

## Wyniki
### Testy na zdjęciach (`conf=0.25`)
- **Tylko VisDrone:**
  - **Zdjęcie 1 (małe auto):** `YOLOv8n` wykrył auto (**46%**); `YOLO11s` nie wykrył pojazdu.
  - **Zdjęcie 2 (duże auto):** `YOLOv8n` wykrył szczegół zamiast auta (**47%**); `YOLO11s` również wykrył szczegół zamiast auta (**57%**).
    
- **Po dotrenowaniu (oba zbiory):**
  - **Zdjęcie 1 (małe auto):** `YOLOv8n` wykrył auto (**79%**) i fałszywy alarm w tle (**34%**); `YOLO11s` wykrył tylko auto (**83%**).
  - **Zdjęcie 2 (duże auto):** `YOLOv8n` wykrył auto (**68%**); `YOLO11s` wykrył auto (**72%**).
    
- **Po wyeksportowaniu** (`conf=0.40`)
   - **Zdjęcie 1 (małe auto):** `YOLOv8n` wykrył auto (**79%**); `YOLO11s` wykrył tylko auto (**83%**).
   - **Zdjęcie 2 (duże auto):** `YOLOv8n` wykrył auto (**76%**); `YOLO11s` wykrył auto (**79%**).

### FPS modeli (tylko VisDrone) - pomiar wykonano na karcie graficznej NVIDIA Tesla T4 w Google Colab
| nazwa modelu | czas[ms] | FPS |
| :--- | :---: | :---: |
| YOLOv8n | 7.04 | 142.9 |
| YOLO11s | 12.77 | 78.3 |
  
### FPS modeli (oba zbiory) - pomiar wykonano na karcie graficznej NVIDIA Tesla T4 w Google Colab
| model | czas[ms] | FPS |
| :--- | :---: | :---: |
| YOLOv8n (PyTorch FP32) | 7.14 | 140 |
| YOLO11s (PyTorch FP32) | 11.66 | 86.9 |
| YOLOv8n (TensorRT FP16)  | 3.21 | 311.5 |
| YOLO11s (TensorRT FP16) | 5.99 | 166.9 |

### YOLOv8n:
- szybciej działa, wyższy FPS
- lepszy do szybkiego rozpoznawania podczas lotu dronem

### YOLO11s:
- wolniej działa, niższy FPS
- słabszy do rozpoznawania pojazdów podczas lotu dronem, ponieważ wolniej rozpoznaje pojazdy
- lepszy kiedy nie zależy nam aż tak bardzo na czasie, a potrzebujemy wyższej dokładności

## Wnioski ogólne
- lepszym rozwiązaniem byłoby wytrenowanie modeli na zbiorze danych, który zawiera zdjęcia pojazdów z mniejszej odległości zamiast na **VisDrone**
- dobrym rozwiązaniem było dotrenowanie modeli na zbiorze danych **military-vehicle-dataset-v1**, a potem wyeksportowanie modeli do TensorRT - poprawiło to poprawność wykrywania, a potem dwukrotnie zwiększyło FPS
