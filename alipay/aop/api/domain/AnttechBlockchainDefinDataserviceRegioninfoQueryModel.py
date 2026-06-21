#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinDataserviceRegioninfoQueryModel(AlipayModel):
    region_codes: Optional[str] = None
    region_type: Optional[str] = None
