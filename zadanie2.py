import cv2
import numpy as np

def count_red_mm(img):
    """
    Функция для подсчета красных M&M в изображении с использованием Hough преобразования.
    Она также возвращает координаты пикселей красных M&M.

    Параметры:
    img (numpy.ndarray): Входное изображение в формате BGR.

    Возвращает:
    tuple: Число красных M&M и список их координат в формате [x, y].
    """
    # Шаг 1: Преобразуем изображение в цветовую модель HSV
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # Диапазоны для красного цвета (на основе ваших значений H = 356°)
    lower_red1 = np.array([170, 120, 70])  # Нижний предел для красного на высоком оттенке (170°)
    upper_red1 = np.array([180, 255, 255])  # Верхний предел для красного (180°)

    lower_red2 = np.array([0, 120, 70])  # Нижний предел для красного на низком оттенке (0°)
    upper_red2 = np.array([10, 255, 255])  # Верхний предел для красного (10°)

    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    # Объединяем обе маски
    mask = mask1 | mask2

    # Шаг 4: Находим контуры
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    red_coords = []  # Список для координат красных M&M

    # Шаг 5: Фильтруем контуры по площади и находим центроиды
    for contour in contours:
        area = cv2.contourArea(contour)
        if area > 430:  # Фильтруем маленькие контуры
            moments = cv2.moments(contour)
            if moments['m00'] != 0:
                cx = int(moments['m10'] / moments['m00'])
                cy = int(moments['m01'] / moments['m00'])
                red_coords.append([cx, cy])

    # Шаг 6: Возвращаем результат
    return len(red_coords), red_coords, mask

# Загружаем изображение
img = cv2.imread('C:/Users/prinz/Desktop/zadanie/image.png')

# Вызов функции
num_reds, coords, mask = count_red_mm(img)

# Выводим результаты
print("Количество красных M&M:", num_reds)
print("Координаты пикселей красных M&M:", coords)

# Для отладки выводим маску
cv2.imshow('Mask', mask)
cv2.waitKey(0)
cv2.destroyAllWindows()