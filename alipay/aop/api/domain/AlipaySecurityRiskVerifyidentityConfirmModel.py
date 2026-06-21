#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskVerifyidentityConfirmModel(AlipayModel):
    biz_id: Optional[str] = None
    biz_params: Optional[str] = None
    scene_code: Optional[str] = None
    verify_token: Optional[str] = None
