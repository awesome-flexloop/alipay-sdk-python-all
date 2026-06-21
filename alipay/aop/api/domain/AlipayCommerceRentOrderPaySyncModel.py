#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentPayItemDTO import RentPayItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderPaySyncModel(AlipayModel):
    aftersale_id: Optional[str] = None
    order_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    pay_channel: Optional[str] = None
    pay_items: Optional[List[RentPayItemDTO]] = None
    pay_time: Optional[str] = None
    trade_no: Optional[str] = None
