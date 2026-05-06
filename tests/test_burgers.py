import pytest
import allure

class TestBurger:
    
    @allure.title('Инициализация пустого бургера')
    def test_init_burger(self, empty_burger):
        with allure.step('Проверка начального состояния бургера'):
            assert empty_burger.bun is None
            assert empty_burger.ingredients == []

    @allure.title('Установка булок в бургер')
    def test_set_buns(self, empty_burger, bun_mock):
        with allure.step('Установка тестовой булки'):
            empty_burger.set_buns(bun_mock)
        
        with allure.step('Проверка, что булка установлена корректно'):
            assert empty_burger.bun == bun_mock

    @allure.title('Параметризованное добавление ингредиентов')
    @pytest.mark.parametrize("ingredient_count", [1, 2, 3])
    def test_add_ingredients(self, empty_burger, bun_mock, ingredient_mock, ingredient_count):
        with allure.step(f'Подготовка бургера и добавление {ingredient_count} ингредиентов'):
            empty_burger.set_buns(bun_mock)
            for _ in range(ingredient_count):
                empty_burger.add_ingredient(ingredient_mock)
        
        with allure.step('Проверка итогового количества ингредиентов'):
            assert len(empty_burger.ingredients) == ingredient_count

    @allure.title('Удаление ингредиента из бургера')
    def test_remove_ingredient(self, empty_burger, bun_mock, ingredient_mock):
        with allure.step('Создание бургера с одним ингредиентом'):
            empty_burger.set_buns(bun_mock)
            empty_burger.add_ingredient(ingredient_mock)
        
        with allure.step('Удаление ингредиента по индексу 0'):
            empty_burger.remove_ingredient(0)
            
        with allure.step('Проверка, что список ингредиентов пуст'):
            assert len(empty_burger.ingredients) == 0

    @allure.title('Перемещение ингредиентов в списке')
    def test_move_ingredient(self, empty_burger, bun_mock, ingredient_mock):
        with allure.step('Добавление двух разных ингредиентов'):
            empty_burger.set_buns(bun_mock)
            # Для теста перемещения на два объекта
            ingredient_2 = ingredient_mock 
            empty_burger.add_ingredient(ingredient_mock) 
            empty_burger.add_ingredient(ingredient_2)    
            
        with allure.step('Перемещение ингредиента с позиции 0 на 1'):
            empty_burger.move_ingredient(0, 1)
            
        with allure.step('Проверка корректности перемещения'):
            assert empty_burger.ingredients[1] == ingredient_mock

    @allure.title('Расчет итоговой стоимости бургера')
    def test_get_price(self, empty_burger, bun_mock, ingredient_mock):
        bun_mock.get_price.return_value = 100.0
        ingredient_mock.get_price.return_value = 50.0
        with allure.step('Сборка бургера'):
            empty_burger.set_buns(bun_mock)
            empty_burger.add_ingredient(ingredient_mock)   
        with allure.step('Проверка: цена должна быть (100 * 2) + 50 = 250'):
            expected_price = 250.0 
            assert empty_burger.get_price() == expected_price

    @allure.title('Формирование чека (receipt)')
    def test_get_receipt(self, empty_burger, bun_mock, ingredient_mock):
        with allure.step('Сборка бургера'):
            empty_burger.set_buns(bun_mock)
            empty_burger.add_ingredient(ingredient_mock)
        
        with allure.step('Получение текста чека'):
            receipt = empty_burger.get_receipt()
            
        with allure.step('Проверка наличия ключевых данных в чеке'):
            assert bun_mock.get_name() in receipt
            assert ingredient_mock.get_name() in receipt
            assert str(empty_burger.get_price()) in receipt

    @allure.title('Ошибка при удалении по несуществующему индексу')
    def test_remove_invalid_index(self, empty_burger):
        with allure.step('Попытка удалить ингредиент из пустого списка'):
            with pytest.raises(IndexError):
                empty_burger.remove_ingredient(0)