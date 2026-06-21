#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEngineeringInfrastructureAllSyncModel(AlipayModel):
    deal_source: Optional[str] = None
    emp_id: Optional[str] = None
    id: Optional[str] = None
    opinion: Optional[str] = None
    status: Optional[str] = None
