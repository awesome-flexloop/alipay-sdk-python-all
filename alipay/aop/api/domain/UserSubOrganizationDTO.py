#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrganizationContractDTO import OrganizationContractDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserSubOrganizationDTO(AlipayModel):
    id: Optional[str] = None
    org_contract_list: Optional[List[OrganizationContractDTO]] = None
    org_id: Optional[str] = None
    org_name: Optional[str] = None
    role_type: Optional[str] = None
