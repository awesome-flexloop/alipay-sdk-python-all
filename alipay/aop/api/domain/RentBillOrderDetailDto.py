#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentBillOrderDetailDto(AlipayModel):
    actual_amount: Optional[str] = None
    actual_pay_time: Optional[str] = None
    biz_order_id: Optional[str] = None
    installment_no: Optional[str] = None
    pay_channel: Optional[str] = None
    period: Optional[str] = None
    stage: Optional[str] = None
    status: Optional[str] = None
    trade_no: Optional[str] = None
    type: Optional[str] = None
