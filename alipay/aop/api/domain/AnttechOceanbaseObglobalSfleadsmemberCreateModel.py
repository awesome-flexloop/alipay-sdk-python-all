#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SaleForceLeadsMemberCreateDTO import SaleForceLeadsMemberCreateDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalSfleadsmemberCreateModel(AlipayModel):
    salesforce_create_leads_member_request: Optional[SaleForceLeadsMemberCreateDTO] = None
