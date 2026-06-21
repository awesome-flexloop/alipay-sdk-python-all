#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ContractChangeSyncRequest import ContractChangeSyncRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodGfcontractcenterCreateormodifyModel(AlipayModel):
    contract_change_sync_request: Optional[ContractChangeSyncRequest] = None
