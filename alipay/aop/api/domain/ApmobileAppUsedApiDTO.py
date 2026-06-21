#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileAppUsedApiDTO(AlipayModel):
    api_desc: Optional[str] = None
    bundle: Optional[str] = None
    method_info: Optional[str] = None
    stmt: Optional[str] = None
