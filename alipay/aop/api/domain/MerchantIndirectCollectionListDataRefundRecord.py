#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantIndirectCollectionListDataRefundRecord(AlipayModel):
    amount: Optional[str] = None
    origin_order_no: Optional[str] = None
    pay_channel: Optional[str] = None
    refund_status: Optional[str] = None
    trade_time: Optional[str] = None
