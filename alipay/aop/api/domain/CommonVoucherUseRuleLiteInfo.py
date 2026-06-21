#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityDiscountVoucher import ActivityDiscountVoucher
from alipay.aop.api.domain.ActivityExchangeVoucher import ActivityExchangeVoucher
from alipay.aop.api.domain.ActivityFixVoucher import ActivityFixVoucher
from alipay.aop.api.domain.ActivitySpecialVoucher import ActivitySpecialVoucher
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommonVoucherUseRuleLiteInfo(AlipayModel):
    discount_voucher: Optional[ActivityDiscountVoucher] = None
    exchange_voucher: Optional[ActivityExchangeVoucher] = None
    fix_voucher: Optional[ActivityFixVoucher] = None
    special_voucher: Optional[ActivitySpecialVoucher] = None
