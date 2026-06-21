#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherUseTimeInfo import VoucherUseTimeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherUseRuleInfo(AlipayModel):
    payment_restriction_list: Optional[str] = None
    quantity_limit_per_user: Optional[str] = None
    quantity_limit_per_user_period_type: Optional[str] = None
    voucher_max_use_times: Optional[str] = None
    voucher_use_ext_info: Optional[str] = None
    voucher_use_time_info: Optional[VoucherUseTimeInfo] = None
