from datetime import datetime


def evaluate_flex_time(attendance_book):
    standard_time = datetime.strptime('10:00', '%H:%M')

    print('\n--- ĐÁNH GIÁ FLEX-TIME ---')

    for employee in attendance_book:
        clock_in, clock_out = employee['times']

        if clock_out is None:
            print(
                f"{employee['id']} - Chưa hoàn tất chấm công."
            )
            continue

        in_time = datetime.strptime(
            clock_in,
            '%H:%M'
        )

        out_time = datetime.strptime(
            clock_out,
            '%H:%M'
        )

        if in_time > standard_time:
            print(
                f"{employee['id']} - Vi phạm: Đến muộn quá 90 phút."
            )
            continue

        total_hours = (
            out_time - in_time
        ).total_seconds() / 3600

        if total_hours < 9:
            print(
                f"{employee['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ."
            )
        else:
            print(
                f"{employee['id']} - Hợp lệ: Hoàn thành ca làm việc."
            )