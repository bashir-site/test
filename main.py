from src import logger
from src.api_hh import HeadHunterAPI
from src.vacancies import Vacancy
from src.files_handler import JSONSaver, something

from pprint import pprint


def user_interaction() -> None:
    """
        Функцию для взаимодействия с пользователем
    """

    hh_api = HeadHunterAPI()

    while True:
        print("\nВыберите действие:")
        print("1. Поиск вакансий на hh.ru")
        print("2. Показать топ N вакансий по зарплате")
        print("3. Поиск вакансий по ключевому слову")
        # дополнительно
        # print("5. Показать кол-во вакансий в файле")
        # print("6. Поиск по работодателю")
        print("10. Выход")

        choice = input("\nВведите номер действия: ").strip()

        if choice == "1":
            query = input("Введите поисковый запрос: ").strip()
            vacancies = hh_api.get_vacancy(query=query)
            pprint(vacancies)

        elif choice == "2":
            pass



if __name__ == "__main__":
    print(dir(something()))
    print(something().__doc__())
    #user_interaction()

