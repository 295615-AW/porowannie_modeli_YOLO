# porowanie_modeli_YOLO

## Cel projektu
Stworzenie dwóch modeli YOLO (yolov8n oraz yolo11s) do rozpoznawania pojazdów na zajęciach z drona oraz porównanie obu modeli biorąc pod uwagę ich hiperparametry.

## Zbiór danych i trening
Do treningu został wykorzystany podzbiór **VisDrone** (20% danych). Modele były trenowane tylko do rozpoznawania: samochodów, vanów, busów dostawczych, furgonetek, samochodów ciężarowych oraz autobusów - są to wybrane 4 kategorie [3, 4, 5, 8] z wszystkich dostępnych w zbiorze danych **VisDrone**. Wybrany podzbiór oraz klasy zawierają zdjęcia różnych pojazdów z różnej wysokości, pod różnymi kątami oraz oświetleniem.
Oba modele były trenowane na 12 epokach.

## Porównanie modeli z dokumentacji Ultralytics
### YOLOv8n:

<img width="867" height="141" alt="obraz" src="https://github.com/user-attachments/assets/df76eaca-a871-42b8-be63-9b02c425f512" />

- mniejsza dokładność
- wysoki FPS

### YOLO11s:

<img width="1269" height="107" alt="obraz" src="https://github.com/user-attachments/assets/2313eac8-99af-4665-afe7-44d8c0b33e36" />
<img width="866" height="145" alt="obraz" src="https://github.com/user-attachments/assets/92791b14-b2d5-4379-bbd3-c12bf5027aa1" />

- większa dokładność
- mniejszy FPS

## Porównanie modeli na własnych danych uzyskanych podczas treningu
| Metryka | YOLOv8n | YOLO11s |
| :--- | :---: | :---: |
| Precision | 0.355 | 0.348 |
| Recall | 0.258 | 0.264 |
| mAP@0.5 | 0.228 | 0.230 |
| mAP@0.5:0.95 | 0.122 | 0.124 |
