#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsClaimDetailDTO(AlipayModel):
    claim_fee: Optional[str] = None
    liability_code: Optional[str] = None
    liability_name: Optional[str] = None
    resolve_reason: Optional[str] = None
