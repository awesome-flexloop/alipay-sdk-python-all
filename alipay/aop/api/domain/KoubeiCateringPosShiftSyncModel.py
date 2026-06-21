#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShopPosSchedule import ShopPosSchedule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringPosShiftSyncModel(AlipayModel):
    schedules: Optional[List[ShopPosSchedule]] = None
    shop_id: Optional[str] = None
