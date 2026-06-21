#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringPosStallrepairModifyModel(AlipayModel):
    dish_id: Optional[str] = None
    shop_id: Optional[str] = None
    stall_id: Optional[str] = None
