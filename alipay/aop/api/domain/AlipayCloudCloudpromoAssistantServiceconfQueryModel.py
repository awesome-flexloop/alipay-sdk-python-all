#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAssistantServiceconfQueryModel(AlipayModel):
    scene_type: Optional[str] = None
    session_id: Optional[str] = None
    source_id: Optional[str] = None
