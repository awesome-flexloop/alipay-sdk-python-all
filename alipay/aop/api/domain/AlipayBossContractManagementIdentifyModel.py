#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BatchInfo import BatchInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossContractManagementIdentifyModel(AlipayModel):
    biz_source: Optional[str] = None
    contracts: Optional[List[BatchInfo]] = None
