#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentItemInfo import RentItemInfo
from alipay.aop.api.domain.RentPriceInfo import RentPriceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SimpleOrderInfo(AlipayModel):
    item_info_list: Optional[List[RentItemInfo]] = None
    order_id: Optional[str] = None
    order_title: Optional[str] = None
    price_info: Optional[RentPriceInfo] = None
