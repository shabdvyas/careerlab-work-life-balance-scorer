# factor: (weight, ideal_min, ideal_max, unit)
FACTORS = {
    "work_hours_per_week": (25, 35, 45, "h/week"),
    "sleep_hours_per_night": (20, 7, 9, "h/night"),
    "exercise_sessions_week": (15, 3, 6, "sessions"),
    "screen_free_hours_day": (10, 2, 6, "h/day"),
    "family_social_hours_week": (15, 8, 20, "h/week"),
    "days_off_per_month": (15, 6, 10, "days"),
}

def factor_score(value, lo, hi):
    if lo <= value <= hi:
        return 100.0
    distance = lo - value if value < lo else value - hi
    span = max(hi - lo, 1)
    return max(0.0, 100 - 45 * distance / span)

def score_week(week):
    details, total, weight_sum = {}, 0, 0
    for name, (weight, lo, hi, unit) in FACTORS.items():
        s = factor_score(week[name], lo, hi)
        details[name] = (week[name], unit, round(s), lo, hi)
        total += s * weight
        weight_sum += weight
    overall = round(total / weight_sum, 1)
    risk = "Low" if overall >= 75 else "Moderate" if overall >= 55 else "High" if overall >= 40 else "Severe"
    return overall, risk, details

def recommendations(details):
    tips = []
    for name, (value, unit, s, lo, hi) in details.items():
        if s < 70:
            direction = "increase" if value < lo else "reduce"
            tips.append(f"{direction.capitalize()} {name.replace('_', ' ')} "
                        f"(now {value} {unit}, ideal {lo}-{hi})")
    return tips

def main():
    weeks = [
        {"work_hours_per_week": 58, "sleep_hours_per_night": 6, "exercise_sessions_week": 1,
         "screen_free_hours_day": 1, "family_social_hours_week": 5, "days_off_per_month": 3},
        {"work_hours_per_week": 48, "sleep_hours_per_night": 7, "exercise_sessions_week": 3,
         "screen_free_hours_day": 2, "family_social_hours_week": 9, "days_off_per_month": 5},
        {"work_hours_per_week": 42, "sleep_hours_per_night": 8, "exercise_sessions_week": 4,
         "screen_free_hours_day": 3, "family_social_hours_week": 12, "days_off_per_month": 7},
    ]
    print("=== Work-Life Balance Scorer ===")
    scores = []
    for i, week in enumerate(weeks, 1):
        overall, risk, details = score_week(week)
        scores.append(overall)
        print(f"\nWeek {i}: score {overall}/100 - burnout risk: {risk}")
        for name, (value, unit, s, lo, hi) in details.items():
            bar = "#" * (s // 10)
            print(f"  {name:<28} {value:>4} {unit:<9} {s:>3} [{bar:<10}]")
        for tip in recommendations(details):
            print(f"  -> {tip}")
    trend = round(scores[-1] - scores[0], 1)
    print(f"\nTrend over {len(weeks)} weeks: {trend:+} points")

if __name__ == "__main__":
    main()
