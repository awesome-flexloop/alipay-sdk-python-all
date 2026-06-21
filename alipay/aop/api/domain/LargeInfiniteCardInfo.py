#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LargeInfiniteCardInfo(AlipayModel):
    account_balance: Optional[str] = None
    bank_account_name: Optional[str] = None
    bank_account_no: Optional[str] = None
    bank_branch: Optional[str] = None
    bank_branch_code: Optional[str] = None
    bank_name: Optional[str] = None
    open_place: Optional[str] = None
