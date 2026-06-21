#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecycleInfoForm import RecycleInfoForm
from alipay.aop.api.domain.RepayBankInfo import RepayBankInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FsFundInfoForm(AlipayModel):
    amount: Optional[str] = None
    fund_principal: Optional[str] = None
    fund_provider: Optional[str] = None
    fund_type: Optional[str] = None
    fund_user_id: Optional[str] = None
    recycle_info: Optional[RecycleInfoForm] = None
    repay_bank_info: Optional[RepayBankInfo] = None
