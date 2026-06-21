#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PromoInfo import PromoInfo
from alipay.aop.api.domain.VoucherSingleItemInfo import VoucherSingleItemInfo
from alipay.aop.api.domain.VoucherTimeRule import VoucherTimeRule
from alipay.aop.api.domain.VoucherUseScopeInfo import VoucherUseScopeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherTemplate(AlipayModel):
    available_time_rule: Optional[List[VoucherTimeRule]] = None
    date_type: Optional[str] = None
    expire_time: Optional[str] = None
    item_info: Optional[VoucherSingleItemInfo] = None
    promo_info: Optional[PromoInfo] = None
    promo_type: Optional[str] = None
    send_time: Optional[str] = None
    template_id: Optional[str] = None
    threshold_amount: Optional[str] = None
    unavailable_time_rule: Optional[List[VoucherTimeRule]] = None
    use_scope_info: Optional[VoucherUseScopeInfo] = None
    voucher_desc: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_quantity: Optional[str] = None
    voucher_type: Optional[str] = None
