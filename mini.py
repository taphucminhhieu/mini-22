import logging
logging.basicConfig(
    filename='devicex_log.log',
    level=logging.INFO,  # Nhìn thấy toàn bộ luồng điều tra từ mức DEBUG trở lên
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)


devices = [
    {'id': 'M01', 'location': 'Mechanical Shop A',
        'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},

    {'id': 'M02', 'location': 'Assembly Line B',
        'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}

]


def find_input(devices_list, id_input):
    for index, value in enumerate(devices_list):
        if id_input == value['id']:
            # trùng thì index
            return index
        # không trùng 1
    return -1


# case 1:


def show_devices(devices_list):

    if devices_list == []:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        logger.info(
            f"Mã thiết bị này không tồn tại trong danh sách hệ thống")
    else:
        print(f"--- Danh sách thiết bị giám sát --- ")
        print(f"{'MÃ TB':<10} | {'VỊ TRÍ PHÂN XƯỞNG':<20} | {'CHỈ SỐ':<14} | {'CHI SỐ MỚI':<14} | {'TRẠNG THÁI':<15}")
        print("_"*90)
        for devices in devices_list:
            print(
                f"{devices['id']:<10} | {devices['location']:<20} | {devices['old_index']:>14} | {devices['new_index']:>14} | {devices['status']:<15} | ")
        print("_"*90)

# case 2


def update_indices(devices_list):
    id_update = input("nhập mã thiết bị : ")

    check = True
    if find_input(devices_list, id_update) == -1:
        print("Không thấy id cần tìm ")
        logger.warning(
            f" Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        check = False
        return

    while True:
        try:
            old_update = int(input("nhập chỉ số cũ: ").strip())
            new_udpate = int(input("nhập chỉ số mới: ").strip())

            if old_update > new_udpate:
                print(
                    "[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!")
                logger.warning(
                    f"[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ")
                continue

            if old_update < 0 or new_udpate < 0:
                print(
                    f"[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")
                logger.warning(
                    f"[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")

            index = find_input(devices_list, id_update)

            devices_list[index]['old_index'] = old_update
            devices_list[index]['new_index'] = new_udpate

        except ValueError:
            print("sai định dạng")
        break

# case :3


def status_warning(devices_list):
    id_check = input("Nhập mã thiết bị cần tìm : ").strip().title()

    check = True
    if find_input(devices_list, id_check) == -1:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        logger.info(
            "[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        check = False
        return

    if check:
        index = find_input(devices_list, id_check)
        if devices_list[index]['status'] == 'Overload ':
            print(
                "[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
            logger.warning(
                '[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!')
        devices_list[index]['status'] = 'Overload'
        print(
            f"[Thành công]: thiết bị {id_check} đã được kích hoạt trạng thái OVERLOAD")


# case 4:
def toltal_and_energy_costs(devices_list):
    total_energy = 0

    for device in devices_list:
        total_energy += device['new_index'] - device['old_index']

    base_cost = total_energy * 3000

    if total_energy >= 50000:
        discount_percent = 3
        final_cost = base_cost * 0.97
    else:
        discount_percent = 0
        final_cost = base_cost

    return total_energy, discount_percent, final_cost


def main():
    try:
        choice = 0
        while True:
            choice = input('''
    ==========================================
        SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN
    ==========================================

    1. Xem danh sách thiết bị giám sát
    2. Cập nhật chỉ số điện tiêu thụ (Check-in)
    3. Kích hoạt trạng thái cảnh báo quá tải
    4. Tính tổng lượng điện & Chi phí năng lượng
    5. Thoát chương trình

    ------------------------------------------
    Mời chọn chức năng (1-5): ''')

            match choice:
                case '1':
                    print("")
                    show_devices(devices)
                case '2':
                    update_indices(devices)
                case '3':
                    print(" --- KÍCH HOẠT TRẠNG THÁU CẢNH BÁO --- ")
                    status_warning(devices)
                case '4':
                    print(" --- BÁO CÁO NĂNG LƯỢNG ---")
                    total_energy, discount_percent, final_cost = toltal_and_energy_costs(
                        devices)

                    print(f"Tổng lượng điện tiêu thụ: {total_energy:,} kWh")
                    print(f"Mức chiết khấu áp dụng: {discount_percent}%")
                    print(
                        f"Tổng chi phí sau chiết khấu: {final_cost:,.0f} VND")

                    logger.info(
                        f"Tổng điện tiêu thụ: {total_energy} kWh | "
                        f"Chiết khấu: {discount_percent}% | "
                        f"Thành tiền: {final_cost:.0f} VND"
                    )
                case 5:
                    print("Cảm ơn bạn đã sử dụng hệ thống Smart Energy Monitor!")
                    break

                case _:
                    print(
                        "[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!"
                    )
    except ValueError:
        print(
            "[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!"
        )


if __name__ == '__main__':
    main()
