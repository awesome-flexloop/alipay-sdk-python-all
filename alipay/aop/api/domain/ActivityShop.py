#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityShop(AlipayModel):
    shop_address: Optional[str] = None
    shop_id: Optional[str] = None
    shop_latitude: Optional[str] = None
    shop_longitude: Optional[str] = None
    shop_name: Optional[str] = None
