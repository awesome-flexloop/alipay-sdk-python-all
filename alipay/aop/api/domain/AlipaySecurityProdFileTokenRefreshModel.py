#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdFileTokenRefreshModel(AlipayModel):
    access_token: Optional[str] = None
    emp_id: Optional[str] = None
    refresh_token: Optional[str] = None
    source_system_id: Optional[str] = None
    tenant: Optional[str] = None
