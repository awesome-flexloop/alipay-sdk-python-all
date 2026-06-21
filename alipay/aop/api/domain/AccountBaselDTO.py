#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccountBaselDTO(AlipayModel):
    account_id: Optional[str] = None
    account_name: Optional[str] = None
    account_status: Optional[str] = None
    agreement_no: Optional[str] = None
    available_balance: Optional[str] = None
    freeze_balance: Optional[str] = None
    profit_status: Optional[str] = None
    yesterday_profit: Optional[str] = None
