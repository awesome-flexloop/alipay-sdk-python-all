# -*- coding: utf-8 -*-
"""测试 AlipayModel dataclass 基类。"""
from dataclasses import dataclass, field
from typing import Optional, List

from alipay.aop.api.util.AlipayModel import AlipayModel


@dataclass
class SimpleModel(AlipayModel):
    name: Optional[str] = None
    amount: Optional[str] = None


@dataclass
class NestedContainer(AlipayModel):
    code: Optional[str] = None
    detail: Optional[SimpleModel] = None
    items: Optional[List[SimpleModel]] = None


class TestAlipayModel:
    """测试 AlipayModel 基类序列化。"""

    def test_to_alipay_dict_simple(self):
        m = SimpleModel(name="test", amount="0.01")
        result = m.to_alipay_dict()
        assert result == {"name": "test", "amount": "0.01"}

    def test_to_alipay_dict_skip_none(self):
        m = SimpleModel(name="test")
        result = m.to_alipay_dict()
        assert result == {"name": "test"}
        assert "amount" not in result

    def test_to_alipay_dict_all_none(self):
        m = SimpleModel()
        result = m.to_alipay_dict()
        assert result == {}

    def test_from_alipay_dict_simple(self):
        d = {"name": "test", "amount": "0.01"}
        m = SimpleModel.from_alipay_dict(d)
        assert m.name == "test"
        assert m.amount == "0.01"

    def test_from_alipay_dict_none_value(self):
        m = SimpleModel.from_alipay_dict(None)
        assert m is None

    def test_from_alipay_dict_partial(self):
        d = {"name": "test"}
        m = SimpleModel.from_alipay_dict(d)
        assert m.name == "test"
        assert m.amount is None

    def test_nested_to_alipay_dict(self):
        inner = SimpleModel(name="sub", amount="1.00")
        outer = NestedContainer(code="200", detail=inner)
        result = outer.to_alipay_dict()
        assert result["code"] == "200"
        assert result["detail"]["name"] == "sub"
        assert result["detail"]["amount"] == "1.00"

    def test_nested_from_alipay_dict(self):
        d = {
            "code": "200",
            "detail": {"name": "sub", "amount": "1.00"}
        }
        m = NestedContainer.from_alipay_dict(d)
        assert m.code == "200"
        assert m.detail.name == "sub"
        assert m.detail.amount == "1.00"

    def test_list_nested_to_alipay_dict(self):
        items = [SimpleModel(name="a"), SimpleModel(name="b")]
        m = NestedContainer(code="200", items=items)
        result = m.to_alipay_dict()
        assert len(result["items"]) == 2
        assert result["items"][0]["name"] == "a"

    def test_list_nested_from_alipay_dict(self):
        d = {
            "code": "200",
            "items": [{"name": "a"}, {"name": "b"}]
        }
        m = NestedContainer.from_alipay_dict(d)
        assert len(m.items) == 2
        assert m.items[0].name == "a"

    def test_method_on_non_dataclass_raises(self):
        class PlainClass(AlipayModel):
            pass
        try:
            PlainClass().to_alipay_dict()
            assert False, "应抛出 TypeError"
        except TypeError:
            pass
