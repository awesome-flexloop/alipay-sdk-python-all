#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AbilityResourceConsume import AbilityResourceConsume
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenServicemarketResourceCreateModel(AlipayModel):
    ability_resource_consume: Optional[List[AbilityResourceConsume]] = None
    execution_time_end: Optional[str] = None
    execution_time_start: Optional[str] = None
    open_id: Optional[str] = None
    outer_code: Optional[str] = None
    record_id: Optional[str] = None
    record_unit: Optional[str] = None
    uid: Optional[str] = None
