#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetManagementDetail import AssetManagementDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetSupplyDetail(AlipayModel):
    apply_type: Optional[str] = None
    assemble_type: Optional[str] = None
    management_details: Optional[List[AssetManagementDetail]] = None
