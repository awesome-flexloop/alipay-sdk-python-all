#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoney import MultiCurrencyMoney
from alipay.aop.api.domain.SubAccountBaseInfo import SubAccountBaseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubAccountBalanceFreezeOrder(AlipayModel):
    freeze_amount: Optional[MultiCurrencyMoney] = None
    memo: Optional[str] = None
    out_biz_no: Optional[str] = None
    source: Optional[str] = None
    sub_account_base_info: Optional[SubAccountBaseInfo] = None
