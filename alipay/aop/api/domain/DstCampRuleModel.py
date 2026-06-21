#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DstCampRuleModel(AlipayModel):
    alipay_cashier: Optional[str] = None
    discount_type: Optional[str] = None
    id: Optional[str] = None
    prize_count_per_account: Optional[str] = None
    product_type: Optional[str] = None
    rule_uuid: Optional[str] = None
    voucher_id: Optional[str] = None
