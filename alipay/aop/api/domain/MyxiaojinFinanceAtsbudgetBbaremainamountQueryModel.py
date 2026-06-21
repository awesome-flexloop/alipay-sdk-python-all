#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MyxiaojinFinanceAtsbudgetBbaremainamountQueryModel(AlipayModel):
    biz_budget_apply_code: Optional[str] = None
