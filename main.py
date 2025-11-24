from pyscript import document

def operation(event):
    text = document.getElementById("text")
    text.innerHTML = ""
    try:
        English = float(document.getElementById("num1").value)
        Math = float(document.getElementById("num2").value)
        Science = float(document.getElementById("num3").value)
        Filipino = float(document.getElementById("num4").value)
        PE = float(document.getElementById("num5").value)
        ICT = float(document.getElementById("num6").value)
    except Exception:
        document.getElementById("text").innerText = "Please enter numbers in all subject fields."
        return
    text = document.getElementById("text")
    calculate = (English + Math + Science + Filipino + PE + ICT) / 6
    result = f"GWA: {calculate:.2f}"
    text.innerHTML = result