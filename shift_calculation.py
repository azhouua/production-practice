# -*- coding: utf-8 -*-
import datetime

def main():
    print("=" * 40)
    print("   РАСЧЕТ ВЫПОЛНЕНИЯ СМЕННОГО ЗАДАНИЯ")
    print("=" * 40)

    # 输入数据
    product_name = input("Введите название продукта: ")
    plan = float(input("Введите плановое задание (в тоннах): "))
    fact = float(input("Введите фактически произведено (в тоннах): "))

    # 计算完成百分比
    if plan > 0:
        percent = (fact / plan) * 100
    else:
        percent = 0

    # 判断是否完成
    if percent >= 100:
        result_text = "ПЛАН ВЫПОЛНЕН"
        result_mark = "Выполнен"
    else:
        result_text = "ПЛАН НЕ ВЫПОЛНЕН"
        result_mark = "Не выполнен"

    # 输出结果
    print("-" * 40)
    print(f"Продукт: {product_name}")
    print(f"Процент выполнения плана: {percent:.2f}%")
    print(f"Результат: {result_text}")
    print("-" * 40)

    # 写入文件
    with open("shift_report.txt", "a", encoding="utf-8") as file:
        file.write(f"{datetime.datetime.now().strftime('%Y-%m-%d %H:%M')} | "
                   f"{product_name} | План: {plan} т | Факт: {fact} т | "
                   f"Выполнено: {percent:.2f}% | {result_mark}\n")
    print("Результат смены сохранен в файл shift_report.txt")

if __name__ == "__main__":
    main()