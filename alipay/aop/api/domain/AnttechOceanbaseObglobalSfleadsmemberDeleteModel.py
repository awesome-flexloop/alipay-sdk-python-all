#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SaleForceLeadsMemberDeleteDTO import SaleForceLeadsMemberDeleteDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalSfleadsmemberDeleteModel(AlipayModel):
    salesforce_delete_leads_member_request: Optional[SaleForceLeadsMemberDeleteDTO] = None
