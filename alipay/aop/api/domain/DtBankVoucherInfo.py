#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DtBankCouponAvailableTime import DtBankCouponAvailableTime
from alipay.aop.api.domain.DtbankActivitySendControlConfigInfo import DtbankActivitySendControlConfigInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankVoucherInfo(AlipayModel):
    activity_send_control_config_info: Optional[DtbankActivitySendControlConfigInfo] = None
    allow_voucher_split: Optional[str] = None
    coupon_available_time: Optional[DtBankCouponAvailableTime] = None
    coupon_instruction_list: Optional[str] = None
    threshold_text: Optional[str] = None
