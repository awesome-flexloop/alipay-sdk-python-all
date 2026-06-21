#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundCouponOrderPagePayModel(AlipayModel):
    amount: Optional[str] = None
    extra_param: Optional[str] = None
    order_title: Optional[str] = None
    out_order_no: Optional[str] = None
    out_request_no: Optional[str] = None
    pay_timeout: Optional[str] = None
