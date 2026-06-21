#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingRefundQueryModel(AlipayModel):
    out_order_no: Optional[str] = None
    out_refund_no: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
