def simplex_method(profits, resources, limits):

    epsilon = 1e-9

    number_of_variables = len(profits)
    number_of_constraints = len(limits)

    # إنشاء أسماء المتغيرات
    variable_names = (
        [f"X{i + 1}" for i in range(number_of_variables)]
        + [f"S{i + 1}" for i in range(number_of_constraints)]
    )

    # إنشاء Objective Row
    objective_row = [-value for value in profits]

    objective_row += [0] * number_of_constraints
    objective_row.append(0)

    tableau = [objective_row]

    # إنشاء Constraint Rows
    for i in range(number_of_constraints):

        row = list(resources[i])

        # إضافة Slack Variables
        for j in range(number_of_constraints):

            if i == j:
                row.append(1)
            else:
                row.append(0)

        row.append(limits[i])

        tableau.append(row)

    # المتغيرات الأساسية في البداية
    basic_variables = [
        number_of_variables + i
        for i in range(number_of_constraints)
    ]

    history = []
    iterations = 0

    def save_tableau(entering="", leaving="", pivot=0, ratios=None):

        history.append({
            "tableau": [row[:] for row in tableau],
            "basic": basic_variables[:],
            "entering": entering,
            "leaving": leaving,
            "pivot": pivot,
            "ratios": ratios or []
        })

    # حفظ الجدول الابتدائي
    save_tableau()

    while True:

        # تحديد Entering Variable
        entering_column = min(
            range(number_of_variables + number_of_constraints),
            key=lambda j: tableau[0][j]
        )

        # لو مفيش قيمة سالبة يبقى وصلنا للحل الأمثل
        if tableau[0][entering_column] >= -epsilon:
            break

        # حساب Ratios
        ratios = []

        for i in range(1, number_of_constraints + 1):

            coefficient = tableau[i][entering_column]

            if coefficient > epsilon:

                ratio = tableau[i][-1] / coefficient

                ratios.append((ratio, i))

        # لو مفيش Ratios يبقى الحل غير محدود
        if not ratios:
            raise ValueError("The solution is unbounded.")

        # تحديد Leaving Variable
        minimum_ratio, leaving_row = min(
            ratios,
            key=lambda item: (item[0], item[1])
        )

        leaving_variable = basic_variables[leaving_row - 1]

        entering_name = variable_names[entering_column]
        leaving_name = variable_names[leaving_variable]

        # تحديد Pivot Element
        pivot = tableau[leaving_row][entering_column]

        # قسمة صف Pivot على قيمة Pivot
        tableau[leaving_row] = [
            value / pivot
            for value in tableau[leaving_row]
        ]

        # تصفير باقي العناصر في عمود Pivot
        for i in range(number_of_constraints + 1):

            if i != leaving_row:

                factor = tableau[i][entering_column]

                tableau[i] = [
                    tableau[i][j] -
                    factor * tableau[leaving_row][j]
                    for j in range(len(tableau[i]))
                ]

        # تحديث Basic Variables
        basic_variables[leaving_row - 1] = entering_column

        iterations += 1

        # حفظ الجدول بعد كل Iteration
        save_tableau(
            entering=entering_name,
            leaving=leaving_name,
            pivot=pivot,
            ratios=ratios
        )

        if iterations > 1000:
            raise ValueError("Maximum iterations reached.")

    # استخراج الحل النهائي
    solution = [0] * number_of_variables

    for i, variable in enumerate(basic_variables):

        if variable < number_of_variables:

            solution[variable] = tableau[i + 1][-1]

    maximum_profit = tableau[0][-1]

    return solution, maximum_profit, iterations, history