'''
PHAN TICH GIAI PHAP CHO HE THONG QUAN LY SAN PHAM YODY:

1. INPUT/OUTPUT:
   - Input:
     + Lua chon tu menu (so nguyen tu 1 den 5) tu ban phim.
     + Thong tin san pham (ma, ten, gia, so luong) nhap tu ban phim.
   - Output:
     + Hien thi menu.
     + Hien thi danh sach san pham.
     + Thong bao ket qua thao tac (them, cap nhat, xoa, loi).

2. DE XUAT GIAI PHAP:
   - Su dung mot list de luu danh sach san pham (product_list).
   - Moi san pham la mot dict co cac key: "product_id", "product_name", "price", "quantity".
   - Su dung vong lap while de duy trì chuong trinh cho den khi chon lua chon 5.
   - Su dung ham input() de nhan du lieu va ham print() de hien thi.
   - Su dung cac ham: .strip(), .upper(), int(), try-except de xu ly loi va chuan hoa du lieu.
   - Kiem tra tinh hop le:
     + Ma san pham khong duoc trung.
     + Gia va so luong phai la so nguyen duong (> 0).
     + Lua chon menu phai tu 1-5.

3. THUAT TOAN (PSEUDOCODE):
   - Khoi tao product_list = [...]
   - Lặp vô hạn (while True):
     + Hien thi menu.
     + Nhap lua chon.
     + Neu lua chon la 1:
       - Kiem tra list rong? Hien thi thong bao.
       - Neu co du lieu: Hien thi tung phan tu.
     + Neu lua chon la 2:
       - Nhap ma, ten, gia, so luong.
       - Xoa khoang trang va viet hoa ma.
       - Kiem tra gia/so luong > 0.
       - Kiem tra ma trung.
       - Neu hop le: Them vao list.
     + Neu lua chon la 3:
       - Nhap ma san pham can cap nhat.
       - Tim kiem ma nay trong list.
       - Neu tim thay: Nhap ten, gia, so luong moi va cap nhat.
       - Neu khong tim thay: Hien thi loi.
     + Neu lua chon la 4:
       - Nhap ma san pham can xoa.
       - Tim kiem ma nay.
       - Neu tim thay: Xoa phan tu.
       - Neu khong tim thay: Hien thi loi.
     + Neu lua chon la 5:
       - Hien thi thoat va break vong lap.
     + Neu lua chon khong hop le:
       - Hien thi loi va tiep tuc hien thi menu.
'''

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Ao polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quan kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Vay cong so nu",
        "price": 459000,
        "quantity": 10
    }
]

def hien_thi_menu():
    """Hien thi giao dien menu chinh."""
    print("\n===== HE THONG QUAN LY SAN PHAM YODY =====")
    print("1. Hien thi danh sach san pham")
    print("2. Them san pham moi")
    print("3. Cap nhat thong tin san pham")
    print("4. Xoa san pham theo ma")
    print("5. Thoat chuong trinh")
    print("===========================================")

def hien_thi_danh_sach():
    """Chuc nang 1: Hien thi danh sach."""
    print("\nDanh sach san pham hien tai:")
    if not product_list:
        print("Danh sach san pham hien dang trong.")
        return

    for index, product in enumerate(product_list, start=1):
        print(f"{index}. Ma SP: {product['product_id']} | Ten: {product['product_name']} | Gia: {product['price']} | So luong: {product['quantity']}")

def them_san_pham():
    """Chuc nang 2: Them san pham moi."""
    print("\n--- Them san pham moi ---")
    
    # Nhap va chuan hoa ma
    ma_sp_input = input("Nhap ma san pham: ").strip().upper()
    ten_sp = input("Nhap ten san pham: ").strip()
    
    # Xu ly gia
    try:
        gia_sp = int(input("Nhap gia san pham: "))
        if gia_sp <= 0:
            print("Gia/So luong khong hop le")
            return
    except ValueError:
        print("Gia/So luong khong hop le")
        return

    # Xu ly so luong
    try:
        so_luong = int(input("Nhap so luong san pham: "))
        if so_luong <= 0:
            print("Gia/So luong khong hop le")
            return
    except ValueError:
        print("Gia/So luong khong hop le")
        return

    # Kiem tra ma trung
    for p in product_list:
        if p['product_id'] == ma_sp_input:
            print("Ma san pham bi trung")
            return

    # Them san pham
    new_product = {
        "product_id": ma_sp_input,
        "product_name": ten_sp,
        "price": gia_sp,
        "quantity": so_luong
    }
    product_list.append(new_product)
    print("Them san pham thanh cong")

def cap_nhat_san_pham():
    """Chuc nang 3: Cap nhat thong tin."""
    print("\n--- Cap nhat thong tin ---")
    ma_sp_input = input("Nhap ma san pham can cap nhat: ").strip().upper()

    # Tim kiem
    index = None
    for i, p in enumerate(product_list):
        if p['product_id'] == ma_sp_input:
            index = i
            break

    if index is None:
        print("Khong tim thay ma san pham can cap nhat!")
        return

    # Cap nhat
    ten_sp = input("Nhap ten san pham moi: ").strip()
    
    try:
        gia_sp = int(input("Nhap gia san pham moi: "))
        if gia_sp <= 0:
            print("Gia/So luong khong hop le")
            return
    except ValueError:
        print("Gia/So luong khong hop le")
        return

    try:
        so_luong = int(input("Nhap so luong ton kho moi: "))
        if so_luong <= 0:
            print("Gia/So luong khong hop le")
            return
    except ValueError:
        print("Gia/So luong khong hop le")
        return

    product_list[index] ['product_name'] = ten_sp
    product_list[index] ['price'] = gia_sp
    product_list[index] ['quantity'] = so_luong
    print("Cap nhat thanh cong")

def xoa_san_pham():
    """Chuc nang 4: Xoa san pham."""
    print("\n--- Xoa san pham ---")
    ma_sp_input = input("Nhap ma san pham can xoa: ").strip().upper()

    # Tim kiem
    index = None
    for i, p in enumerate(product_list):
        if p['product_id'] == ma_sp_input:
            index = i
            break

    if index is None:
        print("Khong tim thay ma san pham can xoa!")
        return

    # Xoa
    del product_list[index]
    print("Xoa san pham thanh cong")

def main():
    """Ham chinh chinh chuong trinh."""
    while True:
        hien_thi_menu()
        lua_chon = input("Ban chon: ")

        if lua_chon == '1':
            hien_thi_danh_sach()
        elif lua_chon == '2':
            them_san_pham()
        elif lua_chon == '3':
            cap_nhat_san_pham()
        elif lua_chon == '4':
            xoa_san_pham()
        elif lua_chon == '5':
            print("Thoat chuong trinh.")
            break
        else:
            print("Lua chon khong hop le, vui long nhap lai!")

if __name__ == "__main__":
    main()