#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherBalanceRechargeInfo import VoucherBalanceRechargeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherRechargeInfo(AlipayModel):
    recharge_type: Optional[str] = None
    voucher_balance_recharge_info: Optional[VoucherBalanceRechargeInfo] = None
