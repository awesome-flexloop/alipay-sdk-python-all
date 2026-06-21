#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayeeInfo(AlipayModel):
    payee_account_name: Optional[str] = None
    payee_account_no: Optional[str] = None
    payee_bank_code: Optional[str] = None
