#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiscountInfos(AlipayModel):
    amount: Optional[str] = None
    ext_infos: Optional[str] = None
    mdiscount_amount: Optional[str] = None
    name: Optional[str] = None
    platform_discount_amount: Optional[str] = None
    type: Optional[str] = None
