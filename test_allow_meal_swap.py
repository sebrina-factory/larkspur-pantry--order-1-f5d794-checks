from app.rules import HELPERS


def _f():
    assert 'allow_meal_swap' in HELPERS, 'helper allow_meal_swap is not registered'
    return HELPERS['allow_meal_swap']['fn']


def test_allow_meal_swap_example_0():
    assert _f()(**{'declared_allergens': ['nuts'], 'meal_allergens': ['dairy']}) == True

def test_allow_meal_swap_example_1():
    assert _f()(**{'declared_allergens': ['nuts', 'gluten'], 'meal_allergens': ['nuts', 'dairy']}) == False

def test_allow_meal_swap_example_2():
    assert _f()(**{'declared_allergens': [], 'meal_allergens': ['nuts']}) == True


# --- examiner's edge cases ---
def test_allow_meal_swap_both_empty():
    # No declared allergens and no meal allergens → allowed
    assert _f()(declared_allergens=[], meal_allergens=[])


def test_allow_meal_swap_no_declared_allergens():
    # Declared list empty, meal has allergens → allowed
    assert _f()(declared_allergens=[], meal_allergens=["nuts", "dairy"])


def test_allow_meal_swap_no_meal_allergens():
    # Declared allergens present, meal list empty → allowed
    assert _f()(declared_allergens=["nuts", "gluten"], meal_allergens=[])


def test_allow_meal_swap_exact_one_overlap():
    # Single declared allergen matches single meal allergen → reject
    assert not _f()(declared_allergens=["nuts"], meal_allergens=["nuts"])


def test_allow_meal_swap_multiple_overlap():
    # Overlap on any element causes rejection
    assert not _f()(declared_allergens=["nuts", "gluten"], meal_allergens=["dairy", "nuts"])


def test_allow_meal_swap_no_overlap_multiple():
    # Multiple declared and meal allergens but none intersect → allowed
    assert _f()(declared_allergens=["nuts", "gluten"], meal_allergens=["dairy", "soy"])


def test_allow_meal_swap_duplicate_entries():
    # Duplicates in either list should not affect outcome
    assert not _f()(declared_allergens=["nuts", "nuts"], meal_allergens=["nuts", "nuts"])


def test_allow_meal_swap_case_sensitivity():
    # Matching is case‑sensitive; different case should be allowed
    assert _f()(declared_allergens=["Nuts"], meal_allergens=["nuts"])


def test_allow_meal_swap_boundary_length_zero_vs_one():
    # Boundary: declared list length zero vs one element in meal list
    assert _f()(declared_allergens=[], meal_allergens=["gluten"])


def test_allow_meal_swap_boundary_length_one_vs_zero():
    # Boundary: declared list length one vs empty meal list
    assert _f()(declared_allergens=["gluten"], meal_allergens=[])
