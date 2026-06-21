#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryFatigue import DeliveryFatigue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockDeliveryFatigueSyncModel(AlipayModel):
    agreement_no: Optional[str] = None
    delivery_fatigue: Optional[List[DeliveryFatigue]] = None
