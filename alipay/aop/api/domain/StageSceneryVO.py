#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StageSceneryVO(AlipayModel):
    icon: Optional[str] = None
    id: Optional[str] = None
    scenery_gltf_url: Optional[str] = None
    scenery_name: Optional[str] = None
