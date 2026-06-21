# -*- coding: utf-8 -*-
"""验证 @dataclass 版本的 domain 文件与功能等价性。
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from alipay.aop.api.domain.TradeFundBill import TradeFundBill
from alipay.aop.api.domain.VoucherDetail import VoucherDetail
from alipay.aop.api.domain.ContributeDetail import ContributeDetail


class TestDataclassConversion:
    """测试转换后功能等价性。"""

    def test_trade_fund_bill_to_alipay_dict(self):
        """测试 TradeFundBill 的 to_alipay_dict 功能"""
        # @dataclass 版本
        model = TradeFundBill(
            amount="0.01",
            fund_channel="ALIPAYACCOUNT"
        )
        result = model.to_alipay_dict()
        
        assert result == {
            "amount": "0.01",
            "fund_channel": "ALIPAYACCOUNT"
        }

    def test_trade_fund_bill_from_alipay_dict(self):
        """测试 TradeFundBill 的 from_alipay_dict 功能"""
        data = {
            "amount": "0.01",
            "fund_channel": "ALIPAYACCOUNT",
            "fund_type": "DEBIT_CARD"
        }
        model = TradeFundBill.from_alipay_dict(data)
        
        assert model.amount == "0.01"
        assert model.fund_channel == "ALIPAYACCOUNT"
        assert model.fund_type == "DEBIT_CARD"

    def test_voucher_detail_nested_list(self):
        """测试 VoucherDetail 嵌套列表功能"""
        # @dataclass 版本
        voucher = VoucherDetail(
            amount="1.00",
            name="测试券",
            other_contribute_detail=[
                ContributeDetail(contribute_amount="0.50", contribute_type="merchant")
            ]
        )
        result = voucher.to_alipay_dict()

        assert result["amount"] == "1.00"
        assert result["name"] == "测试券"
        assert len(result["other_contribute_detail"]) == 1
        assert result["other_contribute_detail"][0]["contribute_amount"] == "0.50"

    def test_dataclass_skip_none_fields(self):
        """测试跳过 None 值字段"""
        model = TradeFundBill(amount="0.01")
        result = model.to_alipay_dict()
        assert result == {"amount": "0.01"}
        assert "fund_channel" not in result

    def test_empty_dataclass(self):
        """测试空模型"""
        model = TradeFundBill()
        assert model.to_alipay_dict() == {}
        assert model.amount is None

    def test_roundtrip_with_nested(self):
        """测试带嵌套对象的完整来回转换"""
        data = {
            "amount": "2.00",
            "name": "满减券",
            "other_contribute_detail": [
                {"contribute_amount": "1.00", "contribute_type": "merchant"},
                {"contribute_amount": "0.50", "contribute_type": "platform"}
            ]
        }

        model = VoucherDetail.from_alipay_dict(data)
        result = model.to_alipay_dict()

        assert result["amount"] == "2.00"
        assert result["name"] == "满减券"
        assert len(result["other_contribute_detail"]) == 2
        assert result["other_contribute_detail"][0]["contribute_amount"] == "1.00"
        assert result["other_contribute_detail"][1]["contribute_amount"] == "0.50"
