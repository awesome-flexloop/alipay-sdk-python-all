#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MpcDeliveryInfo import MpcDeliveryInfo
from alipay.aop.api.domain.MpcProductResult import MpcProductResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SingleOrderVO(AlipayModel):
    can_sell: Optional[str] = None
    delivery_info_list: Optional[List[MpcDeliveryInfo]] = None
    product_list: Optional[List[MpcProductResult]] = None
