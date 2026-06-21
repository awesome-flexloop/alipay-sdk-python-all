#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotDeviceUpgradeappCreateModel(AlipayModel):
    remark: Optional[str] = None
    sn: Optional[str] = None
    target_app_id: Optional[str] = None
    target_app_version: Optional[str] = None
