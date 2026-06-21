#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskCustomerriskQueryModel(AlipayModel):
    bank_card_no: Optional[str] = None
    business_license_no: Optional[str] = None
    card_no: Optional[str] = None
    cert_no: Optional[str] = None
    company_name: Optional[str] = None
    external_id: Optional[str] = None
    mobile_no: Optional[str] = None
    open_id: Optional[str] = None
    risk_type: Optional[str] = None
    user_id: Optional[str] = None
