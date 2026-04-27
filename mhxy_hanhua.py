import argparse
import logging

import pyautogui

from mhxy import *
from mhxy.mhxy_ocr import ocr_abs


class Hanhua(MhxyScript):
    input_pic = r'resources/hanhua/hanhuaInput.png'
    confirm_pic = r'resources/hanhua/hanhuaConfirm.png'

    def __init__(self, idx=0, text='五本随便来#102', interval=120, confidence=0.9,
                 changWinPos=True, resizeToSmall=False) -> None:
        super().__init__(idx=idx, changWinPos=changWinPos, resizeToSmall=resizeToSmall)
        self.text = text
        self.interval = interval
        self.confidence = confidence

    def _locate_box(self, pic):
        return pyautogui.locateOnScreen(
            pic,
            region=(frame.left, frame.top, frameSize[0], frameSize[1]),
            confidence=self.confidence
        )

    def _locate_center(self, pic):
        box = self._locate_box(pic)
        if box is None:
            return None, None
        return pyautogui.center(box), box

    def _clear_input(self):
        Util.hotKey('ctrl', 'a')
        cooldown(0.2)
        pyautogui.press('backspace')
        cooldown(0.2)

    def _ocr_input_text(self, input_box):
        # Crop slightly inside the located input box to avoid decorative borders.
        region = (
            int(input_box.left + 4),
            int(input_box.top + 2),
            int(max(10, input_box.width - 8)),
            int(max(10, input_box.height - 4)),
        )
        text = ocr_abs(region)
        return ''.join(text.split())

    def _focus_input(self):
        center, input_box = self._locate_center(self.input_pic)
        if center is None:
            log('未找到喊话输入框模板', level=logging.ERROR)
            return None
        pyautogui.leftClick(center.x+100, center.y)
        cooldown(0.5)
        return input_box

    def _fill_text(self, input_box):
        self._clear_input()
        Util.write(self.text)
        cooldown(0.8)
        return True

    def _send(self):
        center, _ = self._locate_center(self.confirm_pic)
        if center is not None:
            pyautogui.leftClick(center.x, center.y)
            cooldown(0.5)
            return True
        pyautogui.press('enter')
        cooldown(0.5)
        return False

    def do_once(self):
        input_box = self._focus_input()
        if input_box is None:
            return False
        if not self._fill_text(input_box):
            log('输入失败，取消本次喊话', level=logging.ERROR)
            return False
        used_confirm = self._send()
        log(f'喊话完成，发送方式: {"按钮" if used_confirm else "回车"}')
        return True

    def do(self):
        while self._stopCheck():
            self.do_once()
            cooldown(self.interval)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='MHXY auto chat by OCR')
    parser.add_argument('-i', '--idx', required=False, default=0, type=int)
    parser.add_argument('-t', '--text', required=False, default='五本随便来#102', type=str)
    parser.add_argument('-it', '--interval', required=False, default=120, type=int)
    parser.add_argument('-c', '--confidence', required=False, default=0.9, type=float)
    parser.add_argument('-rs', '--resizeToSmall', required=False, default='False', type=str)
    args = parser.parse_args()

    log('start hanhua task....')
    Hanhua(
        idx=args.idx,
        text=args.text,
        interval=args.interval,
        confidence=args.confidence,
        resizeToSmall=args.resizeToSmall == 'True'
    ).do()
