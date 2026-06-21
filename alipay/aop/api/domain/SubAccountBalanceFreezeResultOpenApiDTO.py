#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.domain.SubAccountBalanceOpenApiDTO import SubAccountBalanceOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubAccountBalanceFreezeResultOpenApiDTO(AlipayModel):
    freeze_no: Optional[str] = None
    freeze_success_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    sub_account_balance: Optional[SubAccountBalanceOpenApiDTO] = None
