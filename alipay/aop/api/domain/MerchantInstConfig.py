#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantInstConfig(AlipayModel):
    en_name: Optional[str] = None
    order_type: Optional[str] = None
    scene: Optional[str] = None
    zh_name: Optional[str] = None
