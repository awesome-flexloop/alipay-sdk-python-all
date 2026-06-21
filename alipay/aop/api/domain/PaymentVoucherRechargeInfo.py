#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PaymentVoucherAlipayBalanceRechargeInfo import PaymentVoucherAlipayBalanceRechargeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentVoucherRechargeInfo(AlipayModel):
    alipay_balance_recharge_info: Optional[PaymentVoucherAlipayBalanceRechargeInfo] = None
    recharge_type: Optional[str] = None
