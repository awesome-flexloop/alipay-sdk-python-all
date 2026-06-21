#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZFTWithholdingInfo(AlipayModel):
    sign_scene: Optional[str] = None
    withholding_service_feature_name: Optional[str] = None
