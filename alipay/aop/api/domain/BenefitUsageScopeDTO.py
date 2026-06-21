#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitUsageScopeDTO(AlipayModel):
    description: Optional[str] = None
    usage_scope_type: Optional[str] = None
