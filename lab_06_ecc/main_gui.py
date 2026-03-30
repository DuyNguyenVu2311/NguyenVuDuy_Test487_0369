import sys
import requests
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
import ui.ecc as ecc_ui  # Import toàn bộ file ui

class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # TỰ ĐỘNG TÌM CLASS UI (Duy không cần sửa tên nữa)
        ui_class_name = [obj for obj in dir(ecc_ui) if obj.startswith('Ui_')][0]
        ui_class = getattr(ecc_ui, ui_class_name)
        
        self.ui = ui_class()
        self.ui.setupUi(self)
        
        # Kết nối các nút bấm (Đảm bảo objectName trong Qt Designer đúng như dưới đây)
        try:
            self.ui.btn_gen_keys.clicked.connect(self.call_api_gen_keys)
            self.ui.btn_sign.clicked.connect(self.call_api_sign)
            self.ui.btn_verify.clicked.connect(self.call_api_verify)
        except AttributeError as e:
            print(f"Lỗi: Duy đặt tên Object trong Qt Designer sai! {e}")

    def call_api_gen_keys(self):
        url = "http://127.0.0.1:5000/api/ecc/generate_keys"
        try:
            response = requests.get(url)
            if response.status_code == 200:
                QMessageBox.information(self, "Thông báo", response.json()["message"])
        except Exception as e: print(f"Error: {e}")

    def call_api_sign(self):
        url = "http://127.0.0.1:5000/api/ecc/sign"
        payload = {"message": self.ui.txt_info.toPlainText()}
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                self.ui.txt_sign.setPlainText(response.json()['signature'])
                QMessageBox.information(self, "Thành công", "Đã ký thành công!")
        except Exception as e: print(f"Error: {e}")

    def call_api_verify(self):
        url = "http://127.0.0.1:5000/api/ecc/verify"
        payload = {"message": self.ui.txt_info.toPlainText(), "signature": self.ui.txt_sign.toPlainText()}
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                result = "Xác thực THÀNH CÔNG" if response.json()['is_verified'] else "Xác thực THẤT BẠI"
                QMessageBox.information(self, "Kết quả", result)
        except Exception as e: print(f"Error: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())