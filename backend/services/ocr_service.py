

# import pytesseract
# from pdf2image import convert_from_path
# import cv2
# import numpy as np

# from config import POPPLER_PATH, TESSERACT_PATH

# pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH


# def preprocess_image(image):

#     image = cv2.cvtColor(np.array(image), cv2.COLOR_BGR2GRAY)
#     image = cv2.threshold(image,150,255,cv2.THRESH_BINARY)[1]

#     return image


# def extract_text_from_pdf(pdf_path):

#     images = convert_from_path(
#         pdf_path,
#         poppler_path=POPPLER_PATH
#     )

#     pages = []

#     for i, img in enumerate(images):

#         processed = preprocess_image(img)

#         text = pytesseract.image_to_string(processed)

#         pages.append({
#             "page": i + 1,
#             "text": text
#         })

#     return pages





# import pytesseract
# from pdf2image import convert_from_path
# import cv2
# import numpy as np

# from config import POPPLER_PATH, TESSERACT_PATH

# pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH


# def preprocess_image(image):

#     image = cv2.cvtColor(np.array(image), cv2.COLOR_BGR2GRAY)
#     image = cv2.threshold(image, 150, 255, cv2.THRESH_BINARY)[1]

#     return image


# def extract_text_from_pdf(pdf_path):

#     images = convert_from_path(
#         pdf_path,
#         poppler_path=POPPLER_PATH
#     )

#     pages = []

#     for i, img in enumerate(images):

#         processed = preprocess_image(img)

#         text = pytesseract.image_to_string(processed)

#         pages.append({
#             "page": i + 1,
#             "text": text
#         })

#     return pages









import pytesseract
from pdf2image import convert_from_path
import cv2
import numpy as np

from config import POPPLER_PATH, TESSERACT_PATH

pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH


def deskew(image):

    coords = np.column_stack(np.where(image > 0))

    angle = cv2.minAreaRect(coords)[-1]

    if angle < -45:
        angle = -(90 + angle)
    else:
        angle = -angle

    (h, w) = image.shape[:2]

    center = (w // 2, h // 2)

    M = cv2.getRotationMatrix2D(center, angle, 1.0)

    rotated = cv2.warpAffine(
        image,
        M,
        (w, h),
        flags=cv2.INTER_CUBIC,
        borderMode=cv2.BORDER_REPLICATE
    )

    return rotated


def preprocess_image(image):

    # Convert PIL image to numpy
    image = np.array(image)

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Remove noise
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    # Adaptive threshold for messy handwriting / uneven lighting
    thresh = cv2.adaptiveThreshold(
        blur,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11,
        2
    )

    # Deskew the page
    thresh = deskew(thresh)

    return thresh


def extract_text_from_pdf(pdf_path):

    images = convert_from_path(
        pdf_path,
        poppler_path=POPPLER_PATH
    )

    pages = []

    for i, img in enumerate(images):

        processed = preprocess_image(img)

        text = pytesseract.image_to_string(processed)

        pages.append({
            "page": i + 1,
            "text": text
        })

    return pages