# Tổng điểm hiện tại của khách hàng
total_points = 100


def add_reward_points(current_points, points_earned):
    return current_points + points_earned


# Khách được thưởng 50 điểm
total_points = add_reward_points(total_points, 50)

print("Đã cộng thêm 50 điểm.")
print("Tổng điểm hiện tại của khách hàng:", total_points)