"Owner: Finn"

"Test the validation of LLM using hand-written outputs instead of calling the LLM (to save costs)."

from nl2fol.llm.models import Item, ItemType
from nl2fol.llm.validate import check_quote, parse_response, validate_items


def test_valid_answer_parses():
    "A correct {items: [...]} answer gives items and no errors."

    answer = """
    {"items": 
    [
        {"type": "RULE",
         "quote": "Contracts above 50,000 EUR must be reviewed.",
         "formula": "forall x. (value(x) > 50000 -> MustReview(x))"},
        
        {"type": "UNSUPPORTED",
         "quote": "Suppliers must offer a warranty of two years.",
         "reason": "no symbol for warranty period"}
    ]
    }
    """

    items, errors = parse_response(answer)

    expected_rule = Item(
        type=ItemType.RULE,
        quote="Contracts above 50,000 EUR must be reviewed.",
        formula="forall x. (value(x) > 50000 -> MustReview(x))",
    )

    expected_unsupported = Item(
        type=ItemType.UNSUPPORTED,
        quote="Suppliers must offer a warranty of two years.",
        reason="no symbol for warranty period",
    )

    assert errors == []
    assert items == [expected_rule, expected_unsupported]


def test_invalid_json_error():
    "An answer that is not JSON gives an error, no items."

    answer = "Here are the rules I found: contracts must be reviewed."

    items, errors = parse_response(answer)

    assert items == []
    assert len(errors) == 1
    assert "not valid JSON" in errors[0]


def test_missing_fields_errors():
    "A RULE without formula or an UNSUPPORTED without reason gives an error naming the item."

    answer = """
    {"items": 
    [
        {"type": "RULE", "quote": "Contracts must be reviewed."},
        {"type": "UNSUPPORTED", "quote": "Suppliers must offer a warranty."}
    ]
    }
    """

    items, errors = parse_response(answer)

    assert items == []
    assert errors == [
        'item 1: "formula" is missing or empty',
        'item 2: "reason" is missing or empty',
    ]


def test_quote_found_after_normalizing():
    "Curly quotes, dashes and line breaks in the section do not break the quote check."

    section = "The supplier’s “final” offer – in\nwriting – must be reviewed."
    quote = "The supplier's \"final\" offer - in writing - must be reviewed."

    errors = check_quote(quote, section)

    assert errors == []


def test_quote_not_found():
    "A quote the LLM hallucinated which is not in the section gives an error."

    section = "Contracts above 50,000 EUR must be reviewed."
    quote = "Contracts above 90,000 EUR must be reviewed."

    errors = check_quote(quote, section)

    assert len(errors) == 1
    assert "quote not found" in errors[0]
    assert quote in errors[0]


def test_errors_of_all_items_collected(sample_vocabulary):
    "Two bad items give two errors, each starting with its item number."

    section = "Contracts above 50,000 EUR must be reviewed."

    first_item = Item(
        type=ItemType.UNSUPPORTED,
        quote="This sentence is made up.",
        reason="no symbol for this",
    )

    second_item = Item(
        type=ItemType.UNSUPPORTED,
        quote="This one is made up too.",
        reason="no symbol for this",
    )

    errors = validate_items([first_item, second_item], section, sample_vocabulary)

    assert len(errors) == 2
    assert errors[0].startswith("item 1: quote not found")
    assert errors[1].startswith("item 2: quote not found")
