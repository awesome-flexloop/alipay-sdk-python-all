#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CustomerDefineVoucherInfo import CustomerDefineVoucherInfo
from alipay.aop.api.domain.DiscountVoucherInfo import DiscountVoucherInfo
from alipay.aop.api.domain.ExchangeVoucherInfo import ExchangeVoucherInfo
from alipay.aop.api.domain.FixVoucherInfo import FixVoucherInfo
from alipay.aop.api.domain.SpecialVoucherInfo import SpecialVoucherInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherDeductInfo(AlipayModel):
    customer_define_voucher_info: Optional[CustomerDefineVoucherInfo] = None
    discount_voucher_info: Optional[DiscountVoucherInfo] = None
    exchange_voucher_info: Optional[ExchangeVoucherInfo] = None
    fix_voucher_info: Optional[FixVoucherInfo] = None
    special_voucher_info: Optional[SpecialVoucherInfo] = None
    voucher_type: Optional[str] = None
