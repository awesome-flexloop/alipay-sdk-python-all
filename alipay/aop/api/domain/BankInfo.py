#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BankInfo(AlipayModel):
    account_issue_entity_id: Optional[str] = None
    account_issue_entity_name: Optional[str] = None
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    bank_code: Optional[str] = None
