#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndrISVBeneficiaryDTO(AlipayModel):
    beneficiary_id: Optional[str] = None
    beneficiary_name: Optional[str] = None
    country: Optional[str] = None
