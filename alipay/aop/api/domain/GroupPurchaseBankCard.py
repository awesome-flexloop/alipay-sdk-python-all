#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupPurchaseBankCard(AlipayModel):
    account_branch_name: Optional[str] = None
    account_holder_name: Optional[str] = None
    account_inst_city: Optional[str] = None
    account_inst_id: Optional[str] = None
    account_inst_name: Optional[str] = None
    account_inst_province: Optional[str] = None
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    bank_code: Optional[str] = None
    usage_type: Optional[str] = None
