from abc import ABC, abstractmethod

class Companion(ABC):
    def __init__(self, name, level=1, **kwargs):
        if not name or not name.strip():
            raise ValueError("Tên sinh vật không được để trống!")
        self.name = " ".join(name.split()).title()
        self.level = level
        super().__init__(**kwargs)

    @abstractmethod
    def unleash_skill(self):
        pass

    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")

class Pet(Companion):
    def __init__(self, bonus_atk=0, **kwargs):
        self.bonus_atk = bonus_atk
        super().__init__(**kwargs)

    def unleash_skill(self):
        print(f">> {self.name} gầm gừ: Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")

    def __add__(self, other):
        Companion.__add__(self, other)
        return Pet(
            name=f"{self.name} {other.name}", 
            level=self.level + 1, 
            bonus_atk=self.bonus_atk + other.bonus_atk
        )

class Mount(Companion):
    def __init__(self, bonus_speed=0, **kwargs):
        self.bonus_speed = bonus_speed
        super().__init__(**kwargs)

    def unleash_skill(self):
        print(f">> {self.name} hí vang: Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")

    def __add__(self, other):
        Companion.__add__(self, other)
        return Mount(
            name=f"{self.name} {other.name}", 
            level=self.level + 1, 
            bonus_speed=self.bonus_speed + other.bonus_speed
        )

class Dragon(Pet, Mount):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def unleash_skill(self):
        print(f">> {self.name} thị uy:")
        print(f"   - Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")
        print(f"   - Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")

    def __add__(self, other):
        Companion.__add__(self, other)
        return Dragon(
            name=f"{self.name} {other.name}", 
            level=self.level + 1, 
            bonus_atk=self.bonus_atk + other.bonus_atk, 
            bonus_speed=self.bonus_speed + other.bonus_speed
        )

if __name__ == "__main__":
    print("--- CHẠY THỬ MÔ PHỎNG (TEST CASES) ---")
    try:
        c = Companion(name="Test")
    except TypeError as e:
        print(f"Bẫy 1 (Khởi tạo ABC): Bắt thành công lỗi -> {e}")

    p1 = Pet(name="Sói Trắng", bonus_atk=50)
    p2 = Pet(name="Sói Đen", bonus_atk=60)
    p3 = p1 + p2
    print(f"Lai tạo Pet: Nhận được {p3.name} (Cấp {p3.level}, Atk: {p3.bonus_atk})")

    m1 = Mount(name="Ngựa", bonus_speed=10)
    try:
        fail_breed = p1 + m1
    except TypeError as e:
        print(f"Bẫy 2 (Lai tạo dị giáo): Bắt thành công lỗi -> {e}")

    try:
        fail_breed_2 = p1 + 10
    except TypeError as e:
        print(f"Bẫy 2 (Lai tạo với số): Bắt thành công lỗi -> {e}")

    d1 = Dragon(name="Rồng Lửa", bonus_atk=500, bonus_speed=200)
    print(f"Khởi tạo Dragon: Bẫy 3 MRO thành công -> {d1.name} (Atk: {d1.bonus_atk}, Speed: {d1.bonus_speed})")

    print("\n--- TEST ĐA HÌNH (POLYMORPHISM) ---")
    test_equipped = [p3, m1, d1]
    for comp in test_equipped:
        comp.unleash_skill()

    active_companions = []

    while True:
        print("\n===== HỆ THỐNG COMPANION RIKKEI RPG =====")
        print("1. Xem đội hình sinh vật")
        print("2. Triệu hồi Thú cưng (Pet)")
        print("3. Triệu hồi Thú cưỡi (Mount)")
        print("4. Triệu hồi Rồng (Dragon)")
        print("5. Lai tạo sinh vật")
        print("6. Xuất chiến")
        print("7. Thoát game")
        print("=========================================")
        
        select = input("Chọn chức năng (1-7): ").strip()
        
        match select:
            case "1":
                print("--- ĐỘI HÌNH HIỆN TẠI ---")
                if not active_companions:
                    print("Đội hình trống!")
                else:
                    for i, comp in enumerate(active_companions):
                        if type(comp) is Pet:
                            print(f"{i+1}. [Pet] {comp.name} | Cấp: {comp.level} | Atk: +{comp.bonus_atk}")
                        elif type(comp) is Mount:
                            print(f"{i+1}. [Mount] {comp.name} | Cấp: {comp.level} | Speed: +{comp.bonus_speed}")
                        elif type(comp) is Dragon:
                            print(f"{i+1}. [Dragon] {comp.name} | Cấp: {comp.level} | Atk: +{comp.bonus_atk} | Speed: +{comp.bonus_speed}")
            
            case "2":
                print("--- TRIỆU HỒI PET ---")
                while True:
                    name_in = input("Nhập tên Pet: ")
                    try:
                        atk_in = int(input("Nhập chỉ số Atk: "))
                        new_pet = Pet(name=name_in, bonus_atk=atk_in)
                        active_companions.append(new_pet)
                        print(f"Triệu hồi thành công {new_pet.name}!")
                        break
                    except ValueError as e:
                        print(f"Lỗi: {e}. Vui lòng nhập lại!")

            case "3":
                print("--- TRIỆU HỒI MOUNT ---")
                while True:
                    name_in = input("Nhập tên Mount: ")
                    try:
                        speed_in = int(input("Nhập chỉ số Speed: "))
                        new_mount = Mount(name=name_in, bonus_speed=speed_in)
                        active_companions.append(new_mount)
                        print(f"Triệu hồi thành công {new_mount.name}!")
                        break
                    except ValueError as e:
                        print(f"Lỗi: {e}. Vui lòng nhập lại!")

            case "4":
                print("--- TRIỆU HỒI DRAGON ---")
                while True:
                    name_in = input("Nhập tên Dragon: ")
                    try:
                        atk_in = int(input("Nhập chỉ số Atk: "))
                        speed_in = int(input("Nhập chỉ số Speed: "))
                        new_dragon = Dragon(name=name_in, bonus_atk=atk_in, bonus_speed=speed_in)
                        active_companions.append(new_dragon)
                        print(f"Triệu hồi thành công {new_dragon.name}!")
                        break
                    except ValueError as e:
                        print(f"Lỗi: {e}. Vui lòng nhập lại!")

            case "5":
                print("--- LAI TẠO SINH VẬT ---")
                if len(active_companions) < 2:
                    print("Cần ít nhất 2 sinh vật trong đội hình để lai tạo!")
                    continue
                
                for i, comp in enumerate(active_companions):
                    print(f"{i+1}. {comp.name} (Cấp {comp.level} - {type(comp).__name__})")
                
                try:
                    idx1 = int(input("Chọn sinh vật 1 (nhập số): ")) - 1
                    idx2 = int(input("Chọn sinh vật 2 (nhập số): ")) - 1
                    
                    obj1 = active_companions[idx1]
                    obj2 = active_companions[idx2]
                    
                    new_beast = obj1 + obj2
                    active_companions.append(new_beast)
                    
                    active_companions.pop(max(idx1, idx2))
                    active_companions.pop(min(idx1, idx2))
                    
                    print(f">> Lai tạo thành công! Nhận được: {new_beast.name} (Cấp {new_beast.level})")
                except ValueError:
                    print("Vui lòng nhập số thứ tự hợp lệ!")
                except IndexError:
                    print("Số thứ tự không tồn tại trong đội hình!")
                except TypeError as e:
                    print(f"Lai tạo thất bại: {e}")

            case "6":
                print("--- XUẤT CHIẾN ---")
                if not active_companions:
                    print("Đội hình trống, không thể xuất chiến!")
                else:
                    for comp in active_companions:
                        comp.unleash_skill()

            case "7":
                print("Đã thoát game!")
                break

            case _:
                print("Chức năng không hợp lệ! Vui lòng chọn lại.")