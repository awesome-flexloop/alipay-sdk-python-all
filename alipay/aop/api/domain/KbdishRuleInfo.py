#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DefaultInCartInfo import DefaultInCartInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishRuleInfo(AlipayModel):
    biz_type: Optional[str] = None
    default_in_cart_info: Optional[DefaultInCartInfo] = None
    dish_id: Optional[str] = None
    ext_info: Optional[str] = None
    rule_type: Optional[str] = None
    rule_value: Optional[str] = None
    sku_id: Optional[str] = None
    status: Optional[str] = None
