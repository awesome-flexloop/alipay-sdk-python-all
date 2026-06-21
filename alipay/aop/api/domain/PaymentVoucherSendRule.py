#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentVoucherSendRule(AlipayModel):
    max_quantity_by_day: Optional[str] = None
    natural_person_limit: Optional[str] = None
    phone_number_limit: Optional[str] = None
    real_name_limit: Optional[str] = None
    voucher_quantity: Optional[str] = None
    voucher_quantity_limit_per_user: Optional[str] = None
    voucher_quantity_limit_per_user_period_type: Optional[str] = None
