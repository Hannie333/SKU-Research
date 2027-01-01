# SKU-Research

Hiệu chỉnh dự báo nhu cầu theo mức ngân sách trong bổ sung hàng đa SKU, trên dữ liệu Walmart M5.

## Câu hỏi nghiên cứu

1. Khi ngân sách chung siết lại, cải thiện độ chính xác dự báo có còn giúp giảm chi phí tồn kho không?
2. Dự báo được hiệu chỉnh theo chi phí ở từng mức ngân sách có giảm chi phí tồn kho so với dự báo tối ưu RMSE không?
3. Lợi ích của việc hiệu chỉnh đến từ đâu, và có còn khi so với cách ưu tiên SKU lãi cao hoặc khi đổi cửa hàng, ngành hàng và giả định chi phí không?

## Thư mục

| Thư mục | Để gì |
|---|---|
| `data/` | File M5, chỉ để trên máy hoặc Drive của mình, không đưa lên GitHub |
| `src/` | Code dùng chung |
| `notebooks/` | Notebook Colab của từng người |
| `results/` | Bảng kết quả tổng hợp; số liệu đã khóa để ở `results/final/` |
| `figures/` | Hình |
| `paper/` | Bản thảo |

## Cài đặt

**Bước 1. Lấy dữ liệu.** Mỗi người tự làm bằng tài khoản Kaggle của mình.

1. Vào https://www.kaggle.com/competitions/m5-forecasting-accuracy, bấm **Late Submission** và đồng ý điều khoản.
2. Sang tab **Data**, bấm **Download All** để tải file zip.

**Bước 2. Lấy code.** Ở trang repo này bấm **Code → Download ZIP**, giải nén, đổi tên thư mục thành `SKU-Research`.

**Bước 3. Đưa lên Google Drive của mình.** Để thư mục `SKU-Research` ở My Drive, rồi bỏ file zip M5 vào `SKU-Research/data/`. Không bật chia sẻ.

**Bước 4. Mở Google Colab**, tạo notebook mới và chạy:

```
from google.colab import drive
drive.mount('/content/drive')
%cd /content/drive/MyDrive/SKU-Research
!pip install -r requirements.txt
```

**Bước 5. Kiểm tra dữ liệu:**

```
!python src/kiem_tra_du_lieu.py data/m5-forecasting-accuracy.zip
```

Phải thấy 3 dòng `[DUNG]`.

**Bước 6. Chạy thử 1 bộ 100 SKU:**

```
!python src/m5_chay_30_mau.py data/m5-forecasting-accuracy.zip 1
```

Bỏ số `1` ở cuối thì chạy đủ 30 bộ. File này không chạy trên Windows, nên dùng Colab.

## Số để đối chiếu

Số SKU có giá liên tục 157 tuần cuối (việc B2):

| Cửa hàng | HOUSEHOLD | FOODS |
|---|---|---|
| CA_1 | 843 | 1.149 |
| TX_1 | 845 | 1.153 |
| WI_1 | 834 | 1.136 |
| CA_2 | 831 | 866 |
| TX_2 | 844 | 1.159 |
| WI_2 | 836 | 1.151 |

Sai số dự báo của bộ đầu tiên, CA_1 HOUSEHOLD, seed 2026, trên 52 tuần cuối (việc C1):

| Mô hình | RMSE | MAE |
|---|---|---|
| Naive | 3,903 | 2,944 |
| Trung bình trượt 8 tuần | 3,272 | 2,562 |
| ETS | 3,192 | 2,487 |
| Croston-SBA | 3,446 | 2,814 |
| LightGBM | 3,207 | 2,544 |

Chạy với Python 3.13, lightgbm 4.7.0, statsforecast 1.7.6. Phiên bản khác có thể lệch nhẹ ở ETS và LightGBM.
Sai số nằm trong file `ket_qua_30_mau/CA_1_HOUSEHOLD_1.pkl`, mục `acc`.

## Quy ước

- Dùng đúng seed 2026 đến 2030 để ai chạy cũng ra cùng bộ SKU.
- Cửa hàng thăm dò: CA_1, TX_1, WI_1. Cửa hàng kiểm định: CA_2, TX_2, WI_2, **không xem kết quả trước việc E5**.
- Chỉ dùng 52 tuần áp chót để hiệu chỉnh. 52 tuần cuối chỉ để đánh giá.
- Muốn sửa file trong `src/` của người khác thì báo người đó trước.
- Làm xong: đưa file lên repo, dán link vào bảng phân công, chuyển trạng thái **Chờ kiểm tra** và báo Ánh.

## Dữ liệu

University of Nicosia (2020). M5 Forecasting - Accuracy. Kaggle. https://www.kaggle.com/competitions/m5-forecasting-accuracy. Chỉ dùng cho mục đích phi thương mại và nghiên cứu học thuật.
