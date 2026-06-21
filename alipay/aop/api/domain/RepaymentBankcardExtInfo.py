#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RepaymentBankcardExtInfo(AlipayModel):
    account_type: Optional[str] = None
    bank_code: Optional[str] = None
    inst_branch_name: Optional[str] = None
    inst_city: Optional[str] = None
    inst_name: Optional[str] = None
    inst_province: Optional[str] = None
