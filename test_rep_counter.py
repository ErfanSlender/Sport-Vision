from src.rep_counter import RepCounter

counter = RepCounter()

angles = [170, 150, 100, 40, 60, 120, 170]

for angle in angles:
    reps = counter.update(angle)
    print(f'Angle: {angle} | Reps: {reps}')