#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SubAccountBalanceFreezeOrder import SubAccountBalanceFreezeOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncSubaccountBalanceFreezeModel(AlipayModel):
    sub_account_balance_freeze_order: Optional[SubAccountBalanceFreezeOrder] = None
