#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CateringStoreDeliveryInfo(AlipayModel):
    delivery_area: Optional[str] = None
    delivery_fee: Optional[str] = None
    delivery_threshold: Optional[str] = None
