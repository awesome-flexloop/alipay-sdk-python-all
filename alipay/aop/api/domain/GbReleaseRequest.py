#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GbReleaseRequest(AlipayModel):
    amount: Optional[str] = None
    biz_date: Optional[str] = None
    biz_name: Optional[str] = None
    biz_uk_id: Optional[str] = None
    budget_use_type: Optional[str] = None
    currency: Optional[str] = None
    group_budget_code: Optional[str] = None
    tax_included: Optional[str] = None
