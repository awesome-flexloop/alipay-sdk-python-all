#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiServindustryReservationIsvorderSyncModel(AlipayModel):
    arrive_time: Optional[str] = None
    memo: Optional[str] = None
    order_id: Optional[str] = None
    shop_id: Optional[str] = None
