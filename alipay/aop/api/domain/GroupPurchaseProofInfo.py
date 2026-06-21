#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupPurchaseProofInfo(AlipayModel):
    appeal_letter_url: Optional[str] = None
    lease_contract_url: Optional[str] = None
    property_ownership_proof_url: Optional[str] = None
