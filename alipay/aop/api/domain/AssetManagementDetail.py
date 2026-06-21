#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetManagementDetail(AlipayModel):
    check_name: Optional[str] = None
    check_type: Optional[str] = None
    require_phase: Optional[str] = None
    require_resource: Optional[str] = None
