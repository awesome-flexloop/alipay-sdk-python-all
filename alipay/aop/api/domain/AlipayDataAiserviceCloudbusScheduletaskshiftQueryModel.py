#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceCloudbusScheduletaskshiftQueryModel(AlipayModel):
    app_version: Optional[str] = None
    plan_id: Optional[str] = None
