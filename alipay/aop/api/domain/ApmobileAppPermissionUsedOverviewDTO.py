#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileAppPermissionUsedOverviewDTO(AlipayModel):
    permission_code: Optional[str] = None
    permission_name: Optional[str] = None
    permission_type: Optional[str] = None
