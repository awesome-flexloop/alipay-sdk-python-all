#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasOpenAccountConsultModel(AlipayModel):
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    bank_code: Optional[str] = None
    biller_code: Optional[str] = None
    country: Optional[str] = None
    receipt_method: Optional[str] = None
    school_id: Optional[str] = None
    swift_code: Optional[str] = None
