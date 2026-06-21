#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContractInfoVO import ContractInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractBatchInfoOpenApiResult(AlipayModel):
    approval_status: Optional[str] = None
    contract_infos: Optional[List[ContractInfoVO]] = None
