#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PermissionDTO(AlipayModel):
    business_id: Optional[str] = None
    business_name: Optional[str] = None
    permission_code: Optional[str] = None
    permission_name: Optional[str] = None
