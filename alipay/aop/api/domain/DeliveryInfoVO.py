#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryItemInfoVO import DeliveryItemInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryInfoVO(AlipayModel):
    delivery_id: Optional[str] = None
    first_delivery_time: Optional[str] = None
    item_info_list: Optional[List[DeliveryItemInfoVO]] = None
    waybill_id: Optional[str] = None
