#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnterpriseCustomerInfoVO(AlipayModel):
    cert_name: Optional[str] = None
    enterprise_addr: Optional[str] = None
    enterprise_bank_card_name: Optional[str] = None
    enterprise_bank_name: Optional[str] = None
    enterprise_bank_no: Optional[str] = None
    enterprise_phone: Optional[str] = None
    legal_cert_no: Optional[str] = None
    legal_mobile_phone: Optional[str] = None
    legal_name: Optional[str] = None
    unified_social_cert_code: Optional[str] = None
