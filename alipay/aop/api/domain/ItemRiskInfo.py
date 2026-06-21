#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Reasons import Reasons
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemRiskInfo(AlipayModel):
    audit_time: Optional[str] = None
    risk_infos: Optional[Reasons] = None
