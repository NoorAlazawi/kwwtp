from django import forms
from django.utils.translation import get_language
from .models import DailyReading


# تسميات الحقول بالإنجليزية (عند اختيار اللغة الإنجليزية)
EN_LABELS = {
    "clarifier": "Basin", "date": "Date", "flow_q": "Flow Q (m³/day)",
    "ras_percent": "RAS ratio (%)", "was_percent": "WAS ratio (%)",
    "mlss": "MLSS (mg/L)", "sv30": "SV30 (mL/L)",
    "do": "Dissolved oxygen DO (mg/L)", "temperature": "Temperature (°C)",
    "sludge_blanket": "Sludge blanket (m)",
    "tss_in": "TSS in (mg/L)", "tss_out": "TSS out (mg/L)",
    "cod_in": "COD in (mg/L)", "cod_out": "COD out (mg/L)",
    "bod_in": "BOD in (mg/L)", "bod_out": "BOD out (mg/L)", "ph": "pH",
}


def _is_en():
    return (get_language() or "")[:2] == "en"


class BulkReadingForm(forms.ModelForm):
    """نموذج القيم المشتركة لكل الأحواض (تُدخَل مرة واحدة)."""
    class Meta:
        model = DailyReading
        fields = [
            "date", "flow_q", "ras_percent", "was_percent",
            "mlss", "sv30", "do", "temperature",
            "tss_in", "tss_out", "cod_in", "cod_out", "bod_in", "bod_out", "ph",
        ]
        widgets = {"date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["date"].input_formats = ["%Y-%m-%d"]
        en = _is_en()
        if en:
            for name, f in self.fields.items():
                if name in EN_LABELS:
                    f.label = EN_LABELS[name]
            self.fields["flow_q"].label = "Total plant flow Q (m³/day)"
            hints = {
                "flow_q": "Total plant flow (m³/day) — split across 8 basins automatically",
                "ras_percent": "Ratio % only (25–100) — not Qr",
                "was_percent": "Ratio % only (0.3–5) — not Qw",
                "mlss": "MLSS (mg/L)", "sv30": "SV30 (mL/L)",
            }
        else:
            self.fields["flow_q"].label = "التصريف الكلّي Q (م³/يوم)"
            hints = {
                "flow_q": "التصريف الكلّي للمحطة (م³/يوم) — يُقسَّم على ٨ تلقائياً",
                "ras_percent": "نسبة % فقط (25–100) — ليست Qr",
                "was_percent": "نسبة % فقط (0.3–5) — ليست Qw",
                "mlss": "MLSS (mg/L)", "sv30": "SV30 (mL/L)",
            }
        for name, f in self.fields.items():
            css = f.widget.attrs.get("class", "")
            f.widget.attrs["class"] = (css + " ginput").strip()
            if name in hints:
                f.widget.attrs["placeholder"] = hints[name]


class DailyReadingForm(forms.ModelForm):
    class Meta:
        model = DailyReading
        fields = [
            "clarifier", "date", "flow_q", "ras_percent", "was_percent",
            "mlss", "sv30", "do", "temperature", "sludge_blanket",
            "tss_in", "tss_out", "cod_in", "cod_out", "bod_in", "bod_out", "ph",
        ]
        widgets = {"date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["date"].input_formats = ["%Y-%m-%d"]
        en = _is_en()
        if en:
            for name, f in self.fields.items():
                if name in EN_LABELS:
                    f.label = EN_LABELS[name]
            self.fields["flow_q"].label = "Basin flow Q (m³/day)"
            hints = {
                "flow_q": "Single basin flow (m³/day)",
                "ras_percent": "Ratio % only (25–100) — not Qr",
                "was_percent": "Ratio % only (0.3–5) — not Qw",
                "mlss": "MLSS (mg/L)", "sv30": "SV30 (mL/L)",
                "sludge_blanket": "Sludge blanket (m)",
            }
        else:
            hints = {
                "flow_q": "تصريف الحوض الواحد (م³/يوم)",
                "ras_percent": "نسبة % فقط (25–100) — ليست Qr",
                "was_percent": "نسبة % فقط (0.3–5) — ليست Qw",
                "mlss": "MLSS (mg/L)", "sv30": "SV30 (mL/L)",
                "sludge_blanket": "طبقة الحمأة (م)",
            }
        for name, f in self.fields.items():
            css = f.widget.attrs.get("class", "")
            f.widget.attrs["class"] = (css + " ginput").strip()
            if name in hints:
                f.widget.attrs["placeholder"] = hints[name]
