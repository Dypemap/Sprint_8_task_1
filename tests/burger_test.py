from unittest.mock import MagicMock

import pytest

from praktikum.burger import Burger
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


class TestBurger:
    def test_set_buns_assigns_bun(self):
        burger = Burger()
        mock_bun = MagicMock()

        burger.set_buns(mock_bun)

        assert burger.bun is mock_bun

    def test_add_ingredient_appends_to_list(self):
        burger = Burger()
        mock_ingredient = MagicMock()

        burger.add_ingredient(mock_ingredient)

        assert burger.ingredients == [mock_ingredient]

    def test_remove_ingredient_deletes_by_index(self):
        burger = Burger()
        first = MagicMock()
        second = MagicMock()
        burger.ingredients = [first, second]

        burger.remove_ingredient(0)

        assert burger.ingredients == [second]

    def test_move_ingredient_changes_order(self):
        burger = Burger()
        first = MagicMock()
        second = MagicMock()
        third = MagicMock()
        burger.ingredients = [first, second, third]

        burger.move_ingredient(2, 0)

        assert burger.ingredients == [third, first, second]

    @pytest.mark.parametrize(
        'bun_price, ingredient_prices, expected_price',
        [
            (100, [], 200),
            (100, [50], 250),
            (200, [100, 300], 800),
        ],
    )
    def test_get_price_sums_bun_and_ingredients(
        self, bun_price, ingredient_prices, expected_price
    ):
        burger = Burger()
        mock_bun = MagicMock()
        mock_bun.get_price.return_value = bun_price
        burger.set_buns(mock_bun)
        for price in ingredient_prices:
            ingredient = MagicMock()
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)

        assert burger.get_price() == expected_price

    def test_get_receipt_formats_burger_info(self):
        burger = Burger()
        mock_bun = MagicMock()
        mock_bun.get_name.return_value = 'black bun'
        mock_bun.get_price.return_value = 100
        burger.set_buns(mock_bun)

        sauce = MagicMock()
        sauce.get_type.return_value = INGREDIENT_TYPE_SAUCE
        sauce.get_name.return_value = 'hot sauce'
        sauce.get_price.return_value = 50

        filling = MagicMock()
        filling.get_type.return_value = INGREDIENT_TYPE_FILLING
        filling.get_name.return_value = 'cutlet'
        filling.get_price.return_value = 150

        burger.add_ingredient(sauce)
        burger.add_ingredient(filling)

        receipt = burger.get_receipt()

        assert '(==== black bun ====)' in receipt
        assert '= sauce hot sauce =' in receipt
        assert '= filling cutlet =' in receipt
        assert 'Price: 400' in receipt
