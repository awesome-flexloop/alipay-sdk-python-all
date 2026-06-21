#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoney import MultiCurrencyMoney
from alipay.aop.api.domain.UserVo import UserVo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeBillBudgetQueryModel(AlipayModel):
    apply_amount: Optional[MultiCurrencyMoney] = None
    bill_no: Optional[str] = None
    out_request_no: Optional[str] = None
    product_code: Optional[str] = None
    repay_budget_type: Optional[str] = None
    user: Optional[UserVo] = None
