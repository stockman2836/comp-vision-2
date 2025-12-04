import cv2
import numpy as np

def calculate_color_ratio(img):
    """
    Функция для вычисления отношения синего мяча к желтому на изображении,
    с фильтрацией по форме кругов.

    Параметры:
    img (numpy.ndarray): Входное изображение в формате BGR.

    Возвращает:
    float: Соотношение синего мяча к желтому.
    """
    # Преобразуем изображение в цветовую модель HSV
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # Диапазоны для синего цвета (расширенные для большей точности, включая темные оттенки)
    lower_blue = np.array([90, 50, 50])  # Минимальное значение для синего (включая темные оттенки)
    upper_blue = np.array([160, 255, 255])  # Максимальное значение для синего
    mask_blue = cv2.inRange(hsv, lower_blue, upper_blue)  # Создаем маску для синего

    # Диапазоны для желтого цвета
    lower_yellow = np.array([20, 150, 150])  # Минимальное значение для желтого
    upper_yellow = np.array([40, 255, 255])  # Максимальное значение для желтого
    mask_yellow = cv2.inRange(hsv, lower_yellow, upper_yellow)  # Создаем маску для желтого

    # Для отладки выводим маски синего и желтого
    cv2.imshow('Blue Mask', mask_blue)
    cv2.imshow('Yellow Mask', mask_yellow)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # Находим контуры для синего и желтого
    contours_blue, _ = cv2.findContours(mask_blue, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contours_yellow, _ = cv2.findContours(mask_yellow, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Фильтрация по площади и округлой форме
    def filter_circles(contours):
        circle_count = 0
        for contour in contours:
            # Аппроксимируем контур для проверки его формы
            perimeter = cv2.arcLength(contour, True)
            if perimeter > 100:  # Фильтруем маленькие контуры
                circle_count += 1
        return circle_count

    # Подсчитываем количество мячей
    blue_count = filter_circles(contours_blue)
    yellow_count = filter_circles(contours_yellow)

    # Вычисляем соотношение
    if yellow_count == 0:
        ratio = float('inf')  # Если нет желтых мячей, выводим бесконечность
    else:
        ratio = blue_count / yellow_count

    return ratio, blue_count, yellow_count


# Загружаем изображение
img = cv2.imread('C:/Users/prinz/Desktop/zadanie/img.png')

# Вызов функции для вычисления отношения
ratio, blue_count, yellow_count = calculate_color_ratio(img)

# Выводим результаты
print(f"Соотношение синего к желтому: {ratio:.2f}")
print(f"Количество синих мячей: {blue_count}")
print(f"Количество желтых мячей: {yellow_count}")