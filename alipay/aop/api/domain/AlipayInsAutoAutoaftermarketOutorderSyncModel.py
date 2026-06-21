#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsAutoAutoaftermarketOutorderSyncModel(AlipayModel):
    action: Optional[str] = None
    actual_pay_amount: Optional[str] = None
    alipay_id: Optional[str] = None
    biz_time: Optional[str] = None
    category: Optional[str] = None
    out_order_no: Optional[str] = None
    pay_trade_no: Optional[str] = None
    prod_title: Optional[str] = None
