#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SaleForceCreateLeadsParams import SaleForceCreateLeadsParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalSfleadsCreateModel(AlipayModel):
    salesforce_create_leads_request: Optional[SaleForceCreateLeadsParams] = None
