#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreditPricing import CreditPricing
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Credit(AlipayModel):
    available_amt: Optional[str] = None
    credit_amt: Optional[str] = None
    credit_pricing_list: Optional[List[CreditPricing]] = None
    credit_update_reason: Optional[str] = None
    default_credit: Optional[str] = None
    expire_time: Optional[str] = None
    loan_type: Optional[str] = None
    multiple_lend: Optional[str] = None
    product_code: Optional[str] = None
    usable_status: Optional[str] = None
    used_amt: Optional[str] = None
