#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContractManagerProcessSyncRequest import ContractManagerProcessSyncRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoContractProcessSyncModel(AlipayModel):
    batch_no: Optional[str] = None
    flows: Optional[List[ContractManagerProcessSyncRequest]] = None
    sign_platform_code: Optional[str] = None
