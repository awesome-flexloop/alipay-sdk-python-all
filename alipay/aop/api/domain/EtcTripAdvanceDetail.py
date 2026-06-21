#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EtcTripAdvanceDetail(AlipayModel):
    biz_agreement_no: Optional[str] = None
    out_order_id: Optional[str] = None
    pay_time: Optional[str] = None
    plate_no: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
    trip_id: Optional[str] = None
