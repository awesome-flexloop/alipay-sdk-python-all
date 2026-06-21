#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DefiCustCompanyDTO import DefiCustCompanyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinCustomerMemberCreateModel(AlipayModel):
    auth_type: Optional[str] = None
    biz_product: Optional[str] = None
    company_info: Optional[DefiCustCompanyDTO] = None
    did: Optional[str] = None
    member_type: Optional[str] = None
    role_types: Optional[str] = None
    tenant_id: Optional[str] = None
