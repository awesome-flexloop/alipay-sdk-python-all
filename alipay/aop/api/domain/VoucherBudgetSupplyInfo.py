#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherRechargeInfo import VoucherRechargeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherBudgetSupplyInfo(AlipayModel):
    budget_type: Optional[str] = None
    voucher_recharge_info: Optional[VoucherRechargeInfo] = None
