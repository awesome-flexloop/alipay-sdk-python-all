#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcOrderItem import EcOrderItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcOrderInfo(AlipayModel):
    order_info: Optional[EcOrderItem] = None
    sub_order_list: Optional[List[EcOrderItem]] = None
