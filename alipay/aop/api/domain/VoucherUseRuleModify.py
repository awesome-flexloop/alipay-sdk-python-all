#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExchangeVoucherModify import ExchangeVoucherModify
from alipay.aop.api.domain.VoucherAvailableScopeModify import VoucherAvailableScopeModify
from alipay.aop.api.domain.VoucherValidPeriodModify import VoucherValidPeriodModify
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherUseRuleModify(AlipayModel):
    exchange_voucher: Optional[ExchangeVoucherModify] = None
    voucher_available_scope: Optional[VoucherAvailableScopeModify] = None
    voucher_valid_period: Optional[VoucherValidPeriodModify] = None
