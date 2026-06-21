#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserBenefitInfo(AlipayModel):
    end_date: Optional[str] = None
    id: Optional[str] = None
    jump_url: Optional[str] = None
    product_type: Optional[str] = None
    start_date: Optional[str] = None
    sub_title: Optional[str] = None
    title: Optional[str] = None
    voucher_quantity: Optional[str] = None
