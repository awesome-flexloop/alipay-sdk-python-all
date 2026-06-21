#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExtensionMap import ExtensionMap
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GasDiscountInfo(AlipayModel):
    amount: Optional[str] = None
    desc: Optional[str] = None
    discount_id: Optional[str] = None
    ext: Optional[ExtensionMap] = None
    name: Optional[str] = None
    type: Optional[str] = None
