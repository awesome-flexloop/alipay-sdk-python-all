#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryReceiveDTO import DeliveryReceiveDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderDeliveryReceiveModel(AlipayModel):
    delivery_receive_list: Optional[List[DeliveryReceiveDTO]] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    user_id: Optional[str] = None
