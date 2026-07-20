import setup_path
from src.frequency import FrequencyCounter

def run_test():
    print("Running Tests...")

    counter = FrequencyCounter()

    result = counter.analyze("hello")
    assert counter.get_frequency('l') == 2
    assert counter.get_frequency('h') == 1
    assert counter.get_frequency('x') == 0
    print("[PASSED] Test Case 1 (State & Frequency Checking) Passed!")

    counter.analyze("")
    assert counter.get_all_frequencies() == {}
    print("[PASSED] Test Case 2 (Empty Input State Reset) Passed!")

    counter.analyze("A a ")
    assert counter.get_frequency('A') == 1
    assert counter.get_frequency('a') == 1
    assert counter.get_frequency(' ') == 2
    print("[PASSED] Test Case 3 (Spaces & Case Sensitivity) Passed!")
    print("\nAll Tests Passed!")

if __name__ == "__main__":
    run_test()
