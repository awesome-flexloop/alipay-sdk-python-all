#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrustAccountInfo(AlipayModel):
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    bank_branch_code: Optional[str] = None
    bank_branch_name: Optional[str] = None
    bank_name: Optional[str] = None
    personal_acc: Optional[str] = None
