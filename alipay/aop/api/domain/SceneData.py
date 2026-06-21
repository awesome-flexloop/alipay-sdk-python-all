#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SceneDataUnit import SceneDataUnit
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneData(AlipayModel):
    execute_env: Optional[str] = None
    scene_data: Optional[List[SceneDataUnit]] = None
    scene_name: Optional[str] = None
