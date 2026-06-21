#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceCustomerCreateModel(AlipayModel):
    company_email: Optional[str] = None
    company_name: Optional[str] = None
    legal_person_cert_no: Optional[str] = None
    legal_person_cert_type: Optional[str] = None
    legal_person_name: Optional[str] = None
    legal_person_phone_num: Optional[str] = None
    org_code: Optional[str] = None
    role_type: Optional[str] = None
    user_cert_no: Optional[str] = None
    user_cert_type: Optional[str] = None
    user_person_name: Optional[str] = None
    user_phone_num: Optional[str] = None
