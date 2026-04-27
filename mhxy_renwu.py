import argparse

from mhxy import *

# 押镖
class RenWu(MhxyScript):

    def do(self):
        print("========== 任务脚本 do 方法已执行 ==========")
        log("任务打印日志")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='OF Generate')
    parser.add_argument('-ir', '--idxArray', required=False, default='0', type=str)
    args = parser.parse_args()
    indexArr = args.idxArray.split(',')

    def func(idx):
        RenWu(idx=idx).do()

    if len(indexArr) != 1:
        for each in indexArr:
            func(int(each))
    else:
        func(int(indexArr[0]))

