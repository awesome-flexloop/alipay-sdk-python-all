#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessPermission(AlipayModel):
    domain: Optional[str] = None
    permission_code: Optional[str] = None
    source_permission_code: Optional[str] = None
