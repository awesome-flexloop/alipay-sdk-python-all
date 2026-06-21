#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskVerifyidentityCommonQueryModel(AlipayModel):
    cq_type: Optional[str] = None
    env_data: Optional[str] = None
    user_id: Optional[str] = None
