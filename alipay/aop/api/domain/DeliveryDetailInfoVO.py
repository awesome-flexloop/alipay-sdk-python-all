#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryInfoVO import DeliveryInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryDetailInfoVO(AlipayModel):
    delivery_list: Optional[List[DeliveryInfoVO]] = None
    finish_all_delivery: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
