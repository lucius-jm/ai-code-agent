from agents import analyze, refactor, review
from tester import run_tests
from utils import diff

def process(file):
    code = open(file).read()

    print("分析中...")
    print(analyze(code))

    print("优化中...")
    new_code = refactor(code)

    print("Review...")
    print(review(new_code))

    print("Diff:")
    print(diff(code, new_code))

    open(file.replace(".py","_pro.py"),"w").write(new_code)

    print("运行测试...")
    print(run_tests())

if __name__ == "__main__":
    process("example.py")
