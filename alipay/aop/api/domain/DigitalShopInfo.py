#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DigitalShopInfo(AlipayModel):
    digital_shop_address: Optional[str] = None
    digital_shop_id: Optional[str] = None
    digital_shop_name: Optional[str] = None
