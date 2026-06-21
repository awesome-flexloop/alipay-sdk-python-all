#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PosOrderKey import PosOrderKey
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringOrderPayDisburseModel(AlipayModel):
    auth_code: Optional[str] = None
    member_flag: Optional[str] = None
    out_pay_no: Optional[str] = None
    pos_order_key: Optional[PosOrderKey] = None
    timeout: Optional[str] = None
    total_amount: Optional[str] = None
    undiscountable: Optional[str] = None
