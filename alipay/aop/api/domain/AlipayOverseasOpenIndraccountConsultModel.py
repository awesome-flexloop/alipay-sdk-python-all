#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasOpenIndraccountConsultModel(AlipayModel):
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    bank_code: Optional[str] = None
    beneficiary_id: Optional[str] = None
    country: Optional[str] = None
    receipt_method: Optional[str] = None
    scene_type: Optional[str] = None
    swift_code: Optional[str] = None
