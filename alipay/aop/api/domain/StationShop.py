#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StationShop(AlipayModel):
    station_shop_id: Optional[str] = None
    station_shop_name: Optional[str] = None
