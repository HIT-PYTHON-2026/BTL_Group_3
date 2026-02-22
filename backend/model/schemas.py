from pydantic import BaseModel, Field

class SettingsUpdate(BaseModel):
    sensitivity: float = Field(4.0, ge=0, le=9, description="Độ nhạy di chuyển")
    smoothing: float = Field(0.2, ge=0, le=0.7, description="Hệ số làm mượt")
    touch_threshold: float = Field(0.2, ge=0, le=1, description="Ngưỡng chạm tay")
    click_threshold: float = Field(0.35, ge=0, le=1, description="Ngưỡng click")
    double_click_threshold: float = Field(0.15, ge=0, le=0.5, description="Ngưỡng double click")
    cursor_scale: float = Field(1.0, ge=0.5, le=2, description="Độ lớn con chuột")