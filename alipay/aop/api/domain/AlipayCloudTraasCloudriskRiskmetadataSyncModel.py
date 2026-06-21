#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RiskMetaData import RiskMetaData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudTraasCloudriskRiskmetadataSyncModel(AlipayModel):
    risk_meta_data_list: Optional[List[RiskMetaData]] = None
