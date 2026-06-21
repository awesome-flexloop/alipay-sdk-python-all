#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinanceMemberInfo(AlipayModel):
    acct_address: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    member_id: Optional[str] = None
    name: Optional[str] = None
