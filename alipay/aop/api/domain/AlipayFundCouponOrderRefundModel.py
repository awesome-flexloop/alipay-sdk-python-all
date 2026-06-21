#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundCouponOrderRefundModel(AlipayModel):
    amount: Optional[str] = None
    auth_no: Optional[str] = None
    out_request_no: Optional[str] = None
    remark: Optional[str] = None
