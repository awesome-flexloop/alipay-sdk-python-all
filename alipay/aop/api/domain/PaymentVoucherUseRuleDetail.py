#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PaymentFixVoucher import PaymentFixVoucher
from alipay.aop.api.domain.PaymentVoucherValidPeriod import PaymentVoucherValidPeriod
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentVoucherUseRuleDetail(AlipayModel):
    fix_voucher: Optional[PaymentFixVoucher] = None
    use_mode: Optional[str] = None
    use_url: Optional[str] = None
    voucher_quantity_limit_per_user: Optional[str] = None
    voucher_quantity_limit_per_user_period_type: Optional[str] = None
    voucher_valid_period: Optional[PaymentVoucherValidPeriod] = None
