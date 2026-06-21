#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FreigtFlowAuthAccount(AlipayModel):
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    account_pattern: Optional[str] = None
    account_type: Optional[str] = None
    bank_id: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
