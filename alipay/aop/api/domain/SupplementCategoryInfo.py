#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupplementCategoryInfo(AlipayModel):
    supplement_category: Optional[str] = None
    supplement_details_list: Optional[str] = None
    supplement_payment_amt: Optional[str] = None
    supplement_reason_for_customer_service: Optional[str] = None
