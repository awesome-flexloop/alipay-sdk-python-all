#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TuitionAddress import TuitionAddress
from alipay.aop.api.domain.TuitionUserName import TuitionUserName
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TuitionBankAccountDetail(AlipayModel):
    bank_account_no: Optional[str] = None
    bank_bic: Optional[str] = None
    bank_name: Optional[str] = None
    holder_account_name: Optional[TuitionUserName] = None
    holder_address: Optional[TuitionAddress] = None
    routing_number: Optional[str] = None
