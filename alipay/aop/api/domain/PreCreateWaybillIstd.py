#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PreCreateWaybillIstd(AlipayModel):
    coupon_fee: Optional[str] = None
    deliver_fee: Optional[str] = None
    dispatch_duration: Optional[str] = None
    distance: Optional[str] = None
    fee: Optional[str] = None
    insurance_fee: Optional[str] = None
    logistics_code: Optional[str] = None
    logistics_token: Optional[str] = None
    pay_amount: Optional[str] = None
    service_code: Optional[str] = None
    third_code: Optional[str] = None
    third_sub_code: Optional[str] = None
    third_sub_msg: Optional[str] = None
