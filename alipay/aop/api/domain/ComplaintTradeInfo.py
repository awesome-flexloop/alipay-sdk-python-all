#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ComplaintTradeInfo(AlipayModel):
    amount: Optional[str] = None
    complaint_record_id: Optional[str] = None
    gmt_refund: Optional[str] = None
    gmt_trade: Optional[str] = None
    id: Optional[str] = None
    out_no: Optional[str] = None
    status: Optional[str] = None
    status_description: Optional[str] = None
    trade_no: Optional[str] = None
