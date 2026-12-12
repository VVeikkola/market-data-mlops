import pipeline


def test_stops_at_first_failing_step(monkeypatch):
    ran = []

    class Step:
        def __init__(self, name, code):
            self.__name__, self.code = name, code

        def main(self):
            ran.append(self.__name__)
            return self.code

    monkeypatch.setattr(pipeline, "STEPS", [Step("a", 0), Step("b", 1), Step("c", 0)])
    assert pipeline.main() == 1
    assert ran == ["a", "b"]


def test_succeeds_when_all_steps_pass(monkeypatch):
    class Step:
        __name__ = "ok"

        def main(self):
            return 0

    monkeypatch.setattr(pipeline, "STEPS", [Step(), Step()])
    assert pipeline.main() == 0
