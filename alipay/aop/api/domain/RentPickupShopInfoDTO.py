#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPickupShopInfoDTO(AlipayModel):
    address: Optional[str] = None
    alipay_shop_id: Optional[str] = None
    merchant_shop_id: Optional[str] = None
    name: Optional[str] = None
    tel_number: Optional[str] = None
