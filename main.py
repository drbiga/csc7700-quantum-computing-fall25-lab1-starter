from state import State, set_bit
from bitarray import frozenbitarray as ba
from functional import seq


def print_state(state_id: int, state: State) -> None:
    print("STATE ID", state_id)
    print(state)
    print("-" * 80)


def compare_one_bit_state(state: State, expected_values_tuple: tuple[int, int]):
    return (
        state.state[0][1] == expected_values_tuple[0]
        and state.state[1][1] == expected_values_tuple[1]
    )


def create_biased_state(amp1: float, amp2: float):
    state = State(1)
    state.state = state.state.smap(
        lambda bstr, amp: (bstr, amp1 if bstr[0] == 0 else amp2)
    )
    return state


def verify_all_ones():
    state0 = State(1)
    state1 = State(1)
    state1.x(0)

    # ---------------------------------------------
    state0_value_is_always_one = all(
        [compare_one_bit_state(state0.measure(0), (1, 0)) for _ in range(1000)]
    )

    # ---------------------------------------------
    state1_value_is_always_one = all(
        [compare_one_bit_state(state1.measure(0), (1, 0)) for _ in range(1000)]
    )
    print("-" * 80)
    print(
        "Measure |0⟩:",
        state0_value_is_always_one,
    )
    print(
        "Measure |1⟩:",
        state1_value_is_always_one,
    )


def measure_biased(amp0: float, amp1: float) -> float:
    assert amp0**2 + amp1**2 - 1 <= 1e-4
    state_biased = create_biased_state(amp0, amp1)
    return state_biased.measure(0).state[0][1]


def verify_theory():
    n = 1000

    avg_value = sum(measure_biased(0.866, 0.5) for _ in range(n)) / n
    print("-" * 80)
    print(avg_value)


def verify_one_to_one():
    n = 1000
    avg_probability_of_0 = sum(measure_biased(0.707, 0.707) for _ in range(n)) / n
    print("-" * 80)
    print(avg_probability_of_0)


def main():
    verify_all_ones()
    verify_theory()
    verify_one_to_one()


if __name__ == "__main__":
    main()
