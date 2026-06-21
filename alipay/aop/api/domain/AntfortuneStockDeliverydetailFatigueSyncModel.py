#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PositionDeliveryFatigueInfo import PositionDeliveryFatigueInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockDeliverydetailFatigueSyncModel(AlipayModel):
    action: Optional[str] = None
    agreement_no: Optional[str] = None
    position_delivery_model: Optional[List[PositionDeliveryFatigueInfo]] = None
