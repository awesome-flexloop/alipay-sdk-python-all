#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentPickupShopInfoVO import RentPickupShopInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentOrderDeliveryInfoVO(AlipayModel):
    delivery_end_time: Optional[str] = None
    delivery_start_time: Optional[str] = None
    delivery_type: Optional[str] = None
    shop_info: Optional[RentPickupShopInfoVO] = None
