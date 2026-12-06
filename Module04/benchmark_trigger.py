import sqlite3, time

DB_PATH = "Module04/edge.db"

def benchmark_on_file(with_trigger: bool) -> float:
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")

    if not with_trigger:
        conn.execute("DROP TRIGGER IF EXISTS trg_vib_alarm;")
    else:
        conn.execute("""
        CREATE TRIGGER IF NOT EXISTS trg_vib_alarm
        AFTER INSERT ON reading
        FOR EACH ROW
        WHEN NEW.value > 2.0 AND (SELECT metric FROM sensor WHERE sensor_id = NEW.sensor_id) = 'vib_rms'
        BEGIN
            INSERT INTO alarm(sensor_id, ts, value, reason)
            VALUES (NEW.sensor_id, NEW.ts, NEW.value, 'vibration over 2.0 mm/s');
        END;
        """)

    # 10,000 synthetic rows in year 2099 (5,000 breach > 2.0, 5,000 normal)
    rows = [
        (2, f"2099-01-01 {i//3600:02d}:{(i%3600)//60:02d}:{i%60:02d}", 2.5 if i % 2 == 0 else 1.2, 1)
        for i in range(10_000)
    ]

    start = time.perf_counter()
    with conn:
        conn.executemany(
            "INSERT INTO reading(sensor_id, ts, value, interval_s) VALUES (?, ?, ?, ?)",
            rows,
        )
    elapsed = time.perf_counter() - start

    # Remove only the 2099 test rows
    with conn:
        conn.execute("DELETE FROM reading WHERE ts LIKE '2099-%';")
        conn.execute("DELETE FROM alarm WHERE ts LIKE '2099-%';")

    conn.close()
    return elapsed

t_no_trig = benchmark_on_file(False)
t_with_trig = benchmark_on_file(True)

print(f"Without trigger: {t_no_trig*1000:.2f} ms")
print(f"With trigger:    {t_with_trig*1000:.2f} ms (+{((t_with_trig/t_no_trig)-1)*100:.1f}%)")