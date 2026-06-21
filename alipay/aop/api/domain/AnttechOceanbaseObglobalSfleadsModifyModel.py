#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SaleForceUpdateLeadsParams import SaleForceUpdateLeadsParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalSfleadsModifyModel(AlipayModel):
    salesforce_update_leads_request: Optional[SaleForceUpdateLeadsParams] = None
