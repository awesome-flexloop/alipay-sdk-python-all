#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PolicyAccountInfoModel(AlipayModel):
    account_type: Optional[str] = None
    alipay_account: Optional[str] = None
    bank_account_city: Optional[str] = None
    bank_account_city_id: Optional[str] = None
    bank_account_name: Optional[str] = None
    bank_account_province: Optional[str] = None
    bank_account_province_id: Optional[str] = None
    bank_branch_name: Optional[str] = None
    bank_card_account: Optional[str] = None
    bank_inst_code: Optional[str] = None
    bank_name: Optional[str] = None
