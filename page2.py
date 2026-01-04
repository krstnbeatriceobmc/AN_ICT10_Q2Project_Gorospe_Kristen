from pyscript import document

def Grades(event):

    name = document.getElementById("student").value
    student_id = document.getElementById("student_id").value

    try:
        English = float(document.getElementById("english").value)
        Math = float(document.getElementById("math").value)
        Science = float(document.getElementById("science").value)
        Filipino = float(document.getElementById("filipino").value)
        PE = float(document.getElementById("pe").value)
        ICT = float(document.getElementById("ict").value)
    except Exception:
        document.getElementById("result").innerText = "Please enter numbers in all subject fields."
        return

    english_units = 3
    math_units = 4
    science_units = 4
    filipino_units = 3
    pe_units = 2
    ict_units = 3

    total_units = english_units + math_units + science_units + filipino_units + pe_units + ict_units


    result = (
        English * english_units +
        Math * math_units +
        Science * science_units +
        Filipino * filipino_units +
        PE * pe_units +
        ICT * ict_units
    ) / total_units


    result = (English + Math + Science + Filipino + PE + ICT) / 6

    if student_id:
        document.getElementById("result").innerText = f"Hello {name} ({student_id})! Your GWA is: {result:.2f}"
    else:
        document.getElementById("result").innerText = f"Hello {name}! Your GWA is: {result:.2f}"