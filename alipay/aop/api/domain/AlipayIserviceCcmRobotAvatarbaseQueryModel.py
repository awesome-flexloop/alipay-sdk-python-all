#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmRobotAvatarbaseQueryModel(AlipayModel):
    commodity_code: Optional[str] = None
    method_params: Optional[str] = None
    target_method: Optional[str] = None
    tenant_code: Optional[str] = None
