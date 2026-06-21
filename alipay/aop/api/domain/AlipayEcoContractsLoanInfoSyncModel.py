#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcoContractInfo import EcoContractInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoContractsLoanInfoSyncModel(AlipayModel):
    contracts: Optional[List[EcoContractInfo]] = None
    sync_request_id: Optional[str] = None
