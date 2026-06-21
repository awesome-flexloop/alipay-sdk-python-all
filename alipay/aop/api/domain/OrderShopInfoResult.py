#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderShopInfoResult(AlipayModel):
    address: Optional[str] = None
    merchant_shop_id: Optional[str] = None
    name: Optional[str] = None
    phone_num: Optional[str] = None
