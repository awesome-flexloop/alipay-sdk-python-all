#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopRatingInfo(AlipayModel):
    delivery_score: Optional[str] = None
    itemdesc_score: Optional[str] = None
    service_score: Optional[str] = None
