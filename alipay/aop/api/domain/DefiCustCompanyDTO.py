#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DefiCustCompanyDTO(AlipayModel):
    company_cert_no: Optional[str] = None
    company_cert_type: Optional[str] = None
    company_name: Optional[str] = None
    legal_person_cert_no: Optional[str] = None
    legal_person_cert_type: Optional[str] = None
    legal_person_name: Optional[str] = None
