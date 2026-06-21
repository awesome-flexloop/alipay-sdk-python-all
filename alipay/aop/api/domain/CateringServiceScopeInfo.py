#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScopeInfo import ScopeInfo
from alipay.aop.api.domain.TakeAwayScopeInfo import TakeAwayScopeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CateringServiceScopeInfo(AlipayModel):
    pick_up_scope_info: Optional[ScopeInfo] = None
    queue_scope_info: Optional[ScopeInfo] = None
    take_away_scope_info: Optional[List[TakeAwayScopeInfo]] = None
