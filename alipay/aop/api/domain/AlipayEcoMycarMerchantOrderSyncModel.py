#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarMerchantOrderSyncModel(AlipayModel):
    alipay_trade_no: Optional[str] = None
    ext_info: Optional[str] = None
    open_id: Optional[str] = None
    order_pay_time: Optional[str] = None
    order_status: Optional[str] = None
    order_type: Optional[str] = None
    out_order_no: Optional[str] = None
    out_order_time: Optional[str] = None
    partner_id: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_channel: Optional[str] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None
    user_id: Optional[str] = None
    user_phone: Optional[str] = None
