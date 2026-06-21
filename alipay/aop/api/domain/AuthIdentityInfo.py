#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IndirectCertificateInfo import IndirectCertificateInfo
from alipay.aop.api.domain.IndirectFinancialOrgInfo import IndirectFinancialOrgInfo
from alipay.aop.api.domain.IndirectQualificationInfo import IndirectQualificationInfo
from alipay.aop.api.domain.IndirectSupportCredentials import IndirectSupportCredentials
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthIdentityInfo(AlipayModel):
    certificate_info: Optional[IndirectCertificateInfo] = None
    certificate_type: Optional[str] = None
    employer_letter_img: Optional[str] = None
    financial_org_info: Optional[IndirectFinancialOrgInfo] = None
    identity_type: Optional[str] = None
    is_financial_org: Optional[str] = None
    qualification_info_list: Optional[List[IndirectQualificationInfo]] = None
    support_credentials: Optional[IndirectSupportCredentials] = None
