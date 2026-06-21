#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryInfoDTO import DeliveryInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderDeliverySendModel(AlipayModel):
    delivery_list: Optional[List[DeliveryInfoDTO]] = None
    finish_all_delivery: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    ship_done_time: Optional[str] = None
    user_id: Optional[str] = None
