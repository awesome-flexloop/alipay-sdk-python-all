#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserIncomeQueryResponse(AlipayModel):
    amount: Optional[str] = None
    biz_month: Optional[str] = None
    currency_code: Optional[str] = None
    passport_id: Optional[str] = None
    platform_id: Optional[str] = None
