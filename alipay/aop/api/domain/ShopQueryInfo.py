#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopQueryInfo(AlipayModel):
    address: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    name: Optional[str] = None
    pid: Optional[str] = None
    shop_id: Optional[str] = None
    shop_type: Optional[str] = None
    store_id: Optional[str] = None
