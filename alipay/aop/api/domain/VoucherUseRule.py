#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DiscountVoucher import DiscountVoucher
from alipay.aop.api.domain.ExchangeVoucher import ExchangeVoucher
from alipay.aop.api.domain.FixVoucher import FixVoucher
from alipay.aop.api.domain.SpecialVoucher import SpecialVoucher
from alipay.aop.api.domain.VoucherAvailableScope import VoucherAvailableScope
from alipay.aop.api.domain.VoucherValidPeriod import VoucherValidPeriod
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherUseRule(AlipayModel):
    discount_voucher: Optional[DiscountVoucher] = None
    exchange_voucher: Optional[ExchangeVoucher] = None
    fix_voucher: Optional[FixVoucher] = None
    special_voucher: Optional[SpecialVoucher] = None
    voucher_available_scope: Optional[VoucherAvailableScope] = None
    voucher_valid_period: Optional[VoucherValidPeriod] = None
