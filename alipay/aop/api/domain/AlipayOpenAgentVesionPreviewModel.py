#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAgentVesionPreviewModel(AlipayModel):
    app_version: Optional[str] = None
    bundle_id: Optional[str] = None
    enviroment: Optional[str] = None
