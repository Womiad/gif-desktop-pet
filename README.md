# GIF Desktop Pet

一個簡單的 Windows GIF 桌寵小工具。  
可以將透明背景 GIF 放在桌面上播放，並支援拖拉與縮放。

靈感與部分程式碼參考自：  
https://github.com/emptygamer/desktop-pet

GitHub 專案：  
https://github.com/Womiad/gif-desktop-pet

---

# 功能

- 支援透明背景 GIF
- 永遠顯示在最上層
- 右鍵切換鎖定 / 解鎖
- 拖拉移動位置
- 滾輪等比例縮放
- 可自行更換 GIF

---

# 下載

請到 Releases 下載 zip：

https://github.com/Womiad/gif-desktop-pet/releases

---

# 使用方法

解壓縮後執行：

```text
gif-desktop-pet\gif-desktop-pet.exe
```

即可啟動桌寵。

---

# 操作方式

## 鎖定狀態（預設）

- 無法拖拉
- 無法縮放
- 永遠置頂

---

## 解鎖狀態

對圖片按一下右鍵：

- 會出現綠框
- 可以拖拉移動
- 可以使用滑鼠滾輪縮放

再按一次右鍵即可重新鎖定。

---

# 更換 GIF

請將自己的 GIF：

1. 命名為：

```text
pet.gif
```

2. 替換以下路徑中的檔案：

```text
gif-desktop-pet\_internal\image\pet.gif
```

⚠️ 檔名必須是 `pet.gif`，否則程式讀不到。

---

# 系統需求

- Windows
- 不需要安裝 Python

---

# 開發

使用：

- Python
- PySide6
- Pillow
- PyInstaller

---

# 授權

僅供個人使用與學習用途。
