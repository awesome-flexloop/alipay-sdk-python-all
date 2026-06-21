#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DtBankCouponAvailableTime import DtBankCouponAvailableTime
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankFirstBindCardGiftInfo(AlipayModel):
    allow_voucher_split: Optional[str] = None
    assigned_pid_list: Optional[str] = None
    bank_code_config_account_limit: Optional[str] = None
    bind_source_list: Optional[str] = None
    coupon_available_time: Optional[DtBankCouponAvailableTime] = None
    coupon_instruction_list: Optional[str] = None
    threshold_text: Optional[str] = None
