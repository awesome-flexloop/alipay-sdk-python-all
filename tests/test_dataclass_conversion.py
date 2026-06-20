# -*- coding: utf-8 -*-
"""验证 @dataclass 版本的 domain 文件与原版产生相同的序列化结果。"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import importlib.util
from alipay.aop.api.domain.TradeFundBill import TradeFundBill

def load_dataclass_module(name, filepath):
    """Load a .dataclass.py module with a unique name to avoid conflicts."""
    spec = importlib.util.spec_from_file_location(name, filepath)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestDataclassConversion:
    """测试转换后功能等价性。"""

    def test_trade_fund_bill_to_alipay_dict(self):
        dc_mod = load_dataclass_module(
            'TradeFundBill_dc',
            os.path.join(os.path.dirname(__file__), '..', 'alipay', 'aop', 'api', 'domain', 'TradeFundBill.dataclass.py')
        )
        TradeFundBillDC = dc_mod.TradeFundBill

        # 原版
        orig = TradeFundBill()
        orig.amount = "0.01"
        orig.fund_channel = "ALIPAYACCOUNT"
        orig_d = orig.to_alipay_dict()

        # @dataclass 版
        dc = TradeFundBillDC(amount="0.01", fund_channel="ALIPAYACCOUNT")
        dc_d = dc.to_alipay_dict()

        assert orig_d == dc_d, f"to_alipay_dict mismatch:\n  orig={orig_d}\n  dc={dc_d}"

    def test_trade_fund_bill_from_alipay_dict(self):
        dc_mod = load_dataclass_module(
            'TradeFundBill_dc',
            os.path.join(os.path.dirname(__file__), '..', 'alipay', 'aop', 'api', 'domain', 'TradeFundBill.dataclass.py')
        )
        TradeFundBillDC = dc_mod.TradeFundBill

        d = {"amount": "0.01", "fund_channel": "ALIPAYACCOUNT", "fund_type": "DEBIT_CARD"}

        orig = TradeFundBill.from_alipay_dict(d)
        dc = TradeFundBillDC.from_alipay_dict(d)

        assert orig.amount == dc.amount
        assert orig.fund_channel == dc.fund_channel
        assert orig.fund_type == dc.fund_type

    def test_voucher_detail_nested_list(self):
        dc_vmod = load_dataclass_module(
            'VoucherDetail_dc',
            os.path.join(os.path.dirname(__file__), '..', 'alipay', 'aop', 'api', 'domain', 'VoucherDetail.dataclass.py')
        )
        VoucherDetailDC = dc_vmod.VoucherDetail
        # 加载 dataclass 版本的 ContributeDetail
        dc_cmod = load_dataclass_module(
            'ContributeDetail_dc',
            os.path.join(os.path.dirname(__file__), '..', 'alipay', 'aop', 'api', 'domain', 'ContributeDetail.dataclass.py')
        )
        ContributeDetailDC = dc_cmod.ContributeDetail

        # dataclass 版带嵌套列表
        v = VoucherDetailDC(
            amount="1.00",
            name="测试券",
            other_contribute_detail=[
                ContributeDetailDC(contribute_amount="0.50", contribute_type="merchant")
            ]
        )
        result = v.to_alipay_dict()

        assert result["amount"] == "1.00"
        assert result["name"] == "测试券"
        assert len(result["other_contribute_detail"]) == 1
        assert result["other_contribute_detail"][0]["contribute_amount"] == "0.50"

    def test_dataclass_skip_none_fields(self):
        dc_mod = load_dataclass_module(
            'TradeFundBill_dc',
            os.path.join(os.path.dirname(__file__), '..', 'alipay', 'aop', 'api', 'domain', 'TradeFundBill.dataclass.py')
        )
        TradeFundBillDC = dc_mod.TradeFundBill

        dc = TradeFundBillDC(amount="0.01")
        result = dc.to_alipay_dict()
        assert result == {"amount": "0.01"}
        assert "fund_channel" not in result

    def test_empty_dataclass(self):
        dc_mod = load_dataclass_module(
            'TradeFundBill_dc',
            os.path.join(os.path.dirname(__file__), '..', 'alipay', 'aop', 'api', 'domain', 'TradeFundBill.dataclass.py')
        )
        TradeFundBillDC = dc_mod.TradeFundBill

        dc = TradeFundBillDC()
        assert dc.to_alipay_dict() == {}
        assert dc.amount is None

    def test_roundtrip_with_nested(self):
        dc_mod = load_dataclass_module(
            'VoucherDetail_dc',
            os.path.join(os.path.dirname(__file__), '..', 'alipay', 'aop', 'api', 'domain', 'VoucherDetail.dataclass.py')
        )
        VoucherDetailDC = dc_mod.VoucherDetail
        ContributeDetailDC = dc_mod.ContributeDetail

        original = {
            "amount": "2.00",
            "name": "满减券",
            "other_contribute_detail": [
                {"contribute_amount": "1.00", "contribute_type": "merchant"},
                {"contribute_amount": "0.50", "contribute_type": "platform"}
            ]
        }

        # dict -> model -> dict
        model = VoucherDetailDC.from_alipay_dict(original)
        result = model.to_alipay_dict()

        assert result["amount"] == "2.00"
        assert result["name"] == "满减券"
        assert len(result["other_contribute_detail"]) == 2
        assert result["other_contribute_detail"][0]["contribute_amount"] == "1.00"
        assert result["other_contribute_detail"][1]["contribute_amount"] == "0.50"
