#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ObfBillAcceptanceRequest import ObfBillAcceptanceRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseBillAcceptanceSyncModel(AlipayModel):
    obf_bill_acceptance_request: Optional[List[ObfBillAcceptanceRequest]] = None
