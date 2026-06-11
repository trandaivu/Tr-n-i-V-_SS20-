# không thể chia một số cho 0.
# Máy sẽ báo lỗi ValueError
# viết tắt toàn bộ từ ngữ bằng 1 chữ cái,nên đổi thành 1 từ có nghĩa
# phân chia công việc 
player_stats_list = [
    ("Faker", "10", "2", "8"),       
    ("ShowMaker", "15", "0", "10"),  
    ("Chovy", "12", "ba", "5")       
]

def calculate_kda(kills_str, deaths_str, assists_str):
    kills = int(kills_str)
    deaths = int(deaths_str)
    assists = int(assists_str)
    
    # Kiểm tra phép chia cho 0 - sinh ra ZeroDivisionError
    if deaths == 0:
        raise ZeroDivisionError
        
    return (kills + assists) / deaths

def display_kda_leaderboard(dataset):
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player_record in dataset:
        # Unpack dữ liệu rõ ràng theo Clean Code
        player_name = player_record[0]
        kills_str = player_record[1]
        deaths_str = player_record[2]
        assists_str = player_record[3]
        
        try:
            # Gọi hàm xử lý logic tính toán
            kda_result = calculate_kda(kills_str, deaths_str, assists_str)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda_result:.1f}")
            
        except ZeroDivisionError:
            # Xử lý trường hợp hoàn hảo (Deaths = 0)
            print(f"Tuyển thủ {player_name}: KDA Hoàn hảo (Perfect Game)!")
            
        except ValueError:
            # Xử lý trường hợp lỗi dữ liệu từ API
            print(f"Tuyển thủ {player_name}: Lỗi dữ liệu không hợp lệ!")
            
        # Cơ chế an toàn: Vòng lặp vẫn tiếp tục chạy cho các phần tử tiếp theo
        continue
        
    print("--- HOÀN TẤT ---")
display_kda_leaderboard(player_stats_list)