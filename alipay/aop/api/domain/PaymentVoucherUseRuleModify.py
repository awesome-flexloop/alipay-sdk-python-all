#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PaymentVoucherAvailableGoodsModify import PaymentVoucherAvailableGoodsModify
from alipay.aop.api.domain.PaymentVoucherAvailableMerchantModify import PaymentVoucherAvailableMerchantModify
from alipay.aop.api.domain.PaymentVoucherValidPeriodModify import PaymentVoucherValidPeriodModify
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentVoucherUseRuleModify(AlipayModel):
    available_app_ids: Optional[str] = None
    available_goods: Optional[PaymentVoucherAvailableGoodsModify] = None
    available_merchant: Optional[PaymentVoucherAvailableMerchantModify] = None
    available_store_ids: Optional[str] = None
    voucher_valid_period: Optional[PaymentVoucherValidPeriodModify] = None
