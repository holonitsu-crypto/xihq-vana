#!/usr/bin/env python3
"""
Offline model tests for Phase 0C controller semantics.

This does not emulate Vana Client or claim Android runtime validation.
It tests the deterministic routing rules that can be verified without the client.
"""

from dataclasses import dataclass, field


BUTTONS = ("up", "right", "down", "left", "y", "b", "a", "x")

DIRECT_SETS = {
    "y": 1,
    "b": 2,
    "a": 3,
    "x": 4,
    "up": 5,
    "right": 6,
    "down": 7,
    "left": 8,
}


@dataclass
class Model:
    selected_set: int = 1
    direct_used: bool = False
    trigger_order: str = "none"
    side: str = "none"
    dispatches: list = field(default_factory=list)
    ignored_blocked: int = 0
    doubles: list = field(default_factory=list)
    last_tap: dict = field(default_factory=lambda: {"lt": None, "rt": None})
    suspended: bool = False

    def rb_press(self):
        self.direct_used = False

    def rb_release(self):
        if not self.direct_used:
            self.selected_set = self.selected_set % 8 + 1
        self.direct_used = False

    def direct_select(self, button):
        self.selected_set = DIRECT_SETS[button]
        self.direct_used = True

    def trigger(self, button, down, other_held=False):
        if not down:
            return

        if button == "lt" and other_held:
            self.trigger_order = "rt_lt"
            self.side = "rt_lt"
        elif button == "rt" and other_held:
            self.trigger_order = "lt_rt"
            self.side = "lt_rt"
        elif button == "lt":
            self.side = "left"
        elif button == "rt":
            self.side = "right"

    def double(self, button, timestamp_ms):
        previous = self.last_tap[button]
        self.last_tap[button] = timestamp_ms
        if previous is not None and timestamp_ms - previous <= 300:
            self.doubles.append(button)
            self.last_tap[button] = None
            return True
        return False

    def slot(self, button, blocked=False):
        if blocked:
            self.ignored_blocked += 1
            return

        if self.suspended:
            return

        if button in BUTTONS and self.side != "none":
            self.dispatches.append((self.selected_set, self.side, button))

    def recover(self):
        self.suspended = True
        self.side = "none"
        self.trigger_order = "none"
        self.last_tap = {"lt": None, "rt": None}


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def test_direct_sets():
    model = Model()

    for button, expected in DIRECT_SETS.items():
        model.rb_press()
        model.direct_select(button)
        model.rb_release()
        check(model.selected_set == expected, f"{button} did not select set {expected}")

    model.rb_press()
    model.rb_release()
    check(model.selected_set == 1, "plain RB did not cycle after set 8")


def test_rb_release_does_not_advance_after_direct_selection():
    model = Model()
    model.selected_set = 3
    model.rb_press()
    model.direct_select("x")
    model.rb_release()
    check(model.selected_set == 4, "RB release advanced after direct selection")


def test_trigger_order():
    model = Model()
    model.trigger("lt", True, other_held=False)
    model.trigger("rt", True, other_held=True)
    check(model.side == "lt_rt", "LT then RT was not preserved")

    model = Model()
    model.trigger("rt", True, other_held=False)
    model.trigger("lt", True, other_held=True)
    check(model.side == "rt_lt", "RT then LT was not preserved")


def test_double_tap_window():
    model = Model()
    check(not model.double("lt", 1000), "first LT tap became double")
    check(model.double("lt", 1200), "second LT tap did not become double")
    check(model.doubles == ["lt"], "wrong double-tap record")

    model = Model()
    check(not model.double("rt", 1000), "first RT tap became double")
    check(not model.double("rt", 1401), "late RT tap became double")


def test_blocked_input_is_not_dispatched():
    model = Model()
    model.side = "left"
    model.slot("a", blocked=True)
    check(model.dispatches == [], "blocked input dispatched")
    check(model.ignored_blocked == 1, "blocked input was not recorded")


def test_one_press_one_dispatch():
    model = Model()
    model.side = "right"
    model.slot("a")
    check(model.dispatches == [(1, "right", "a")], "slot dispatched incorrectly")


def test_recovery():
    model = Model()
    model.side = "left"
    model.slot("a")
    model.recover()
    model.slot("b")
    check(len(model.dispatches) == 1, "dispatch occurred after recovery")
    check(model.side == "none", "recovery did not clear side")


def main():
    tests = [
        test_direct_sets,
        test_rb_release_does_not_advance_after_direct_selection,
        test_trigger_order,
        test_double_tap_window,
        test_blocked_input_is_not_dispatched,
        test_one_press_one_dispatch,
        test_recovery,
    ]

    for test in tests:
        test()
        print(f"PASS {test.__name__}")

    print(f"{len(tests)} tests passed")


if __name__ == "__main__":
    main()
