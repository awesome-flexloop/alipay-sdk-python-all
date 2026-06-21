#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SaleForceLeadsMemberModifyDTO import SaleForceLeadsMemberModifyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalSfleadsmemberModifyModel(AlipayModel):
    salesforce_update_leads_member_request: Optional[SaleForceLeadsMemberModifyDTO] = None
