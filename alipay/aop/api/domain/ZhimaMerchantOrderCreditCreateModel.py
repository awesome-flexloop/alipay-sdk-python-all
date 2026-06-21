#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantOrderCreditCreateModel(AlipayModel):
    amount: Optional[str] = None
    category: Optional[str] = None
    channel: Optional[str] = None
    deposit: Optional[str] = None
    from_channel: Optional[str] = None
    item_id: Optional[str] = None
    order_process_url: Optional[str] = None
    out_order_no: Optional[str] = None
    overdue_time: Optional[str] = None
    subject: Optional[str] = None
