#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SubAccountBalanceQueryOrder import SubAccountBalanceQueryOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdSubaccountBalanceQueryModel(AlipayModel):
    sub_account_balance_query_order: Optional[SubAccountBalanceQueryOrder] = None
