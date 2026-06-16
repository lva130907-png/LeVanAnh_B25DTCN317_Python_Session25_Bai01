class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self._account_name = ""
        self.account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, name):
        if name.strip() == "":
            print("Tên tài khoản không được để trống")
            return

        self._account_name = name.strip().upper()

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            return

        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return

        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return

        if self.__balance < amount + BankAccount.transaction_fee:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return

        self.__balance -= amount + BankAccount.transaction_fee

        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")

    def display_info(self):
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


current_account = None

while True:
    print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
    print("1. Mở tài khoản mới")
    print("2. Xem thông tin tài khoản")
    print("3. Giao dịch Nạp / Rút tiền")
    print("4. Cập nhật Tên chủ tài khoản")
    print("5. Đổi phí giao dịch hệ thống")
    print("6. Thoát chương trình")

    choice = input("Chọn chức năng (1-6): ")

    if choice == "1":
        print("\n--- MỞ TÀI KHOẢN MỚI ---")

        while True:
            account_number = input("Nhập số tài khoản 10 chữ số: ")

            if BankAccount.validate_account_number(account_number):
                break

            print("Số tài khoản không hợp lệ!")

        account_name = input("Nhập tên chủ tài khoản: ")

        current_account = BankAccount(account_number, account_name)

        print("Mở tài khoản thành công!")
        print(f"Số tài khoản: {current_account.account_number}")
        print(f"Tên chủ tài khoản: {current_account.account_name}")

    elif choice == "2":
        if current_account == None:
            print("Hệ thống chưa có thông tin tài khoản")
            continue

        current_account.display_info()

    elif choice == "3":
        if current_account == None:
            print("Hệ thống chưa có thông tin tài khoản")
            continue
        
        print()
        print("1. Nạp tiền")
        print("2. Rút tiền")

        transaction = input("Chọn loại giao dịch: ")

        try:
            amount = int(input("Nhập số tiền: "))
        except:
            print("Dữ liệu không hợp lệ")
            continue

        if transaction == "1":
            current_account.deposit(amount)

        elif transaction == "2":
            current_account.withdraw(amount)

        print(f"Số dư mới: {current_account.balance:,} VND")

    elif choice == "4":
        if current_account == None:
            print("Hệ thống chưa có thông tin tài khoản")
            continue

        new_name = input("Nhập tên mới: ")
        current_account.account_name = new_name

    elif choice == "5":
        try:
            fee = int(input("Nhập phí giao dịch mới: "))
            BankAccount.update_transaction_fee(fee)
        except:
            print("Dữ liệu không hợp lệ")

    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
        break

    else:
        print("Lựa chọn không hợp lệ")