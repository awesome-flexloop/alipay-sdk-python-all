#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherSendRuleDetail(AlipayModel):
    natural_person_limit: Optional[str] = None
    phone_number_limit: Optional[str] = None
    voucher_quantity: Optional[str] = None
    voucher_quantity_limit_per_user: Optional[str] = None
