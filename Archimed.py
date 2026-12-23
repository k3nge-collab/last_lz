def main():
    ro = 1000  # плотность воды 
    gr = 10  # ускорение свободного падения
    ms = float(input("Введите массу тела (кг): "))
    vl = float(input("Введите объём погружённой части (м³): "))
    pl = float(input("Введите плотность объекта (кг/м³): "))
    fa = lambda gr, vl, ro: gr * vl * ro  # расчёт выталкивающей силы Архимеда
    ft = lambda gr, ms: gr * ms  # расчёт силы тяжести тела
    ok = lambda ft, fa, pl, ro: ft <= fa and pl <= ro  # условие, при котором тело не тонет
    if ok(ft(gr, ms), fa(gr, vl, ro), pl, ro):
        print("Объект плавучий")
    else:
        print("Объект не плавучий")
if __name__ == "__main__":
    main()