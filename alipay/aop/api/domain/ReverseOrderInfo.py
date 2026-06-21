#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemThirdPartyInfo import ItemThirdPartyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReverseOrderInfo(AlipayModel):
    channel_reverse_order_no: Optional[str] = None
    order_status: Optional[str] = None
    refund_amount: Optional[str] = None
    return_item_list: Optional[List[ItemThirdPartyInfo]] = None
