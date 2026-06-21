#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContractConsultResultVO import ContractConsultResultVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InterTradeConsultOpenApiResult(AlipayModel):
    contracts: Optional[List[ContractConsultResultVO]] = None
    need_approval: Optional[str] = None
