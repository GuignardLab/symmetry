class SymmetryAnalysis:
    def __init__(self, *args):
        print("Hello from SymmetryAnalysis")
        self.arg = args[0]


def run_app():
    my_obj = SymmetryAnalysis("Hi!")
    print(f"{my_obj.arg = }")
