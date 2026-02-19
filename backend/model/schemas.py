from pydantic import BaseModel, Field

class SettingsUpdate(BaseModel):
    sensitivity: float = Field(4.0, ge=0, le=9)
    smoothing: float = Field(0.2, ge=0, le=0.7)
    touch_threshold: float = Field(0.2, ge=0, le=1)

    threshold_left_click: float = Field(0.05, ge=0, le=1)
    threshold_right_click: float = Field(0.03, ge=0, le=1)
    threshold_double_click: float = Field(0.3, ge=0, le=0.5)

    cursor_scale: float = Field(1.0, ge=0.5, le=2)
