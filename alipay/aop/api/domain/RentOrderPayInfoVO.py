#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentPayItemVO import RentPayItemVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentOrderPayInfoVO(AlipayModel):
    aftersale_id: Optional[str] = None
    create_time: Optional[str] = None
    order_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_channel: Optional[str] = None
    pay_items: Optional[List[RentPayItemVO]] = None
    pay_method: Optional[str] = None
    status: Optional[str] = None
    trade_no: Optional[str] = None
