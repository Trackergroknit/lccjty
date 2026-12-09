# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
# 对照实验（工作文件）：在 XSTrendLS 基础上只改一项。
from freqtrade.strategy import IntParameter
from XSTrendLS import XSTrendLS


class XSTrendLS_E2_ew(XSTrendLS):
    use_vol_weight = False
