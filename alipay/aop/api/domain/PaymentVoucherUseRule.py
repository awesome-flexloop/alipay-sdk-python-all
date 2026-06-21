#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PaymentFixVoucher import PaymentFixVoucher
from alipay.aop.api.domain.PaymentVoucherAvailableGoods import PaymentVoucherAvailableGoods
from alipay.aop.api.domain.PaymentVoucherAvailableMerchant import PaymentVoucherAvailableMerchant
from alipay.aop.api.domain.PaymentVoucherValidPeriod import PaymentVoucherValidPeriod
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentVoucherUseRule(AlipayModel):
    available_app_ids: Optional[str] = None
    available_goods: Optional[PaymentVoucherAvailableGoods] = None
    available_merchant: Optional[PaymentVoucherAvailableMerchant] = None
    available_store_ids: Optional[str] = None
    fix_voucher: Optional[PaymentFixVoucher] = None
    unavailable_goods_ids: Optional[str] = None
    use_mode: Optional[str] = None
    use_url: Optional[str] = None
    voucher_quantity_limit_per_user: Optional[str] = None
    voucher_quantity_limit_per_user_period_type: Optional[str] = None
    voucher_valid_period: Optional[PaymentVoucherValidPeriod] = None
