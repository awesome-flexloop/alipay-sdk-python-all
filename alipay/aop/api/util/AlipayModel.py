#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据模型基类，提供基于 dataclass 的 to_alipay_dict / from_alipay_dict 通用实现。

使用方法:
    from dataclasses import dataclass
    from alipay.aop.api.util.AlipayModel import AlipayModel

    @dataclass
    class TradeFundBill(AlipayModel):
        fund_channel: Optional[str] = None
        amount: Optional[str] = None

由于 to_alipay_dict/from_alipay_dict 方法通过 dataclasses.fields() 自省实现，
模型类只需声明属性即可，无需手写序列化代码，可减少 ~70% 样板代码。
"""
from dataclasses import dataclass, fields, is_dataclass
from typing import Optional, Any


class AlipayModel:
    """支付宝数据模型基类，提供通用序列化方法。

    仅用于 @dataclass 装饰的类。非 dataclass 类需自行实现 to_alipay_dict/from_alipay_dict。
    """

    def to_alipay_dict(self) -> dict:
        """将模型序列化为支付宝 API 所需的 dict 格式。

        自动跳过值为 None 的字段，递归处理嵌套的 AlipayModel。
        """
        if not is_dataclass(self):
            raise TypeError(
                f"{type(self).__name__} 不是 dataclass，请用 @dataclass 装饰或自行实现 to_alipay_dict"
            )
        result = {}
        for f in fields(self):
            value = getattr(self, f.name)
            if value is None:
                continue
            if isinstance(value, AlipayModel):
                result[f.name] = value.to_alipay_dict()
            elif isinstance(value, list):
                result[f.name] = [
                    v.to_alipay_dict() if isinstance(v, AlipayModel) else v
                    for v in value
                ]
            else:
                result[f.name] = value
        return result

    @classmethod
    def from_alipay_dict(cls, d: dict) -> "AlipayModel":
        """从支付宝 API 返回的 dict 反序列化为模型实例。

        自动创建 dataclass 实例，递归处理嵌套模型。
        """
        if not is_dataclass(cls):
            raise TypeError(
                f"{cls.__name__} 不是 dataclass，请用 @dataclass 装饰或自行实现 from_alipay_dict"
            )
        if d is None:
            return None
        field_types = {f.name: f.type for f in fields(cls)}
        kwargs = {}
        for key, value in d.items():
            if key in field_types:
                field_type = field_types[key]
                inner_type = _unwrap_optional(field_type)
                if isinstance(value, dict) and _is_dataclass_type(field_type):
                    kwargs[key] = inner_type.from_alipay_dict(value)
                elif isinstance(value, list) and _is_dataclass_list_type(field_type):
                    inner_item_type = _get_list_inner_type(field_type)
                    inner_item_type = _unwrap_optional(inner_item_type)
                    if inner_item_type and _is_dataclass_type(inner_item_type):
                        kwargs[key] = [inner_item_type.from_alipay_dict(v) for v in value]
                    else:
                        kwargs[key] = value
                else:
                    kwargs[key] = value
        return cls(**kwargs)


def _is_dataclass_type(tp) -> bool:
    """检查类型是否为 dataclass 且是 AlipayModel 的子类。

    支持 Optional[T]、Union[T, None] 等类型。
    """
    inner = _unwrap_optional(tp)
    try:
        return is_dataclass(inner) and issubclass(inner, AlipayModel)
    except TypeError:
        return False


def _unwrap_optional(tp):
    """从 Optional[T] / Union[T, None] 中提取 T。"""
    import typing
    origin = getattr(tp, '__origin__', None)
    if origin is typing.Union:
        args = getattr(tp, '__args__', ())
        non_none = [a for a in args if a is not type(None)]
        if len(non_none) == 1:
            return non_none[0]
    return tp


def _is_dataclass_list_type(tp) -> bool:
    """检查类型是否为 List[AlipayModel 子类]（含 Optional[List[X]]）。"""
    inner = _unwrap_optional(tp)
    origin = getattr(inner, '__origin__', None)
    if origin is not list:
        return False
    args = getattr(inner, '__args__', None)
    if not args:
        return False
    item_type = _unwrap_optional(args[0])
    return _is_dataclass_type(item_type)


def _get_list_inner_type(tp):
    """获取 List[X] 中的 X 类型（含 Optional[List[X]]）。"""
    inner = _unwrap_optional(tp)
    origin = getattr(inner, '__origin__', None)
    if origin is not list:
        return None
    args = getattr(inner, '__args__', None)
    return args[0] if args else None
