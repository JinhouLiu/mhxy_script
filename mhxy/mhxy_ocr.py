from mhxy import *

try:
    import pytesseract
except ImportError:
    pytesseract = None


def _ensure_tesseract():
    if pytesseract is None:
        raise ImportError('pytesseract 未安装，请先执行 pip install pytesseract')


def _ocr_image(img, type=None):
    _ensure_tesseract()
    config = None
    lang = 'chi_sim'
    if type == 'number':
        config = r'-c tessedit_char_whitelist=0123456789 --psm 6'
    elif type == 'eng':
        lang = 'eng'
    return pytesseract.image_to_string(img, lang=lang, config=config)


def ocr(region, type=None):
    # region format: (relative_x_cm, relative_y_cm, width_px, height_px)
    img = pyautogui.screenshot(
        region=(
            int(winRelativeX(region[0])),
            int(winRelativeY(region[1])),
            int(region[2]),
            int(region[3]),
        )
    )
    return _ocr_image(img, type=type)


def ocr_abs(region, type=None):
    # region format: (left_px, top_px, width_px, height_px)
    img = pyautogui.screenshot(
        region=(
            int(region[0]),
            int(region[1]),
            int(region[2]),
            int(region[3]),
        )
    )
    return _ocr_image(img, type=type)
