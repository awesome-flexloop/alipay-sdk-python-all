#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PropertyAuthInfo import PropertyAuthInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppPropertyAuthSyncModel(AlipayModel):
    auth_info: Optional[List[PropertyAuthInfo]] = None
    operator: Optional[str] = None
