#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ContractSignArea import ContractSignArea
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractCompanyInfo(AlipayModel):
    company_cert_no: Optional[str] = None
    company_name: Optional[str] = None
    legal_person_cert_no: Optional[str] = None
    legal_person_name: Optional[str] = None
    sign_area: Optional[ContractSignArea] = None
