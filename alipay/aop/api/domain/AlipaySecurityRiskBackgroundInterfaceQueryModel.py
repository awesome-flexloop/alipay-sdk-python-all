#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskBackgroundInterfaceQueryModel(AlipayModel):
    params: Optional[str] = None
    partner_name: Optional[str] = None
