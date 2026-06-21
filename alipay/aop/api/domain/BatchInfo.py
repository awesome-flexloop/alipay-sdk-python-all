#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InterTradeContractPartner import InterTradeContractPartner
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BatchInfo(AlipayModel):
    contract_no: Optional[str] = None
    contract_partners: Optional[List[InterTradeContractPartner]] = None
