#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SceneInfo import SceneInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerJobworthSceneUseModel(AlipayModel):
    extra_info: Optional[SceneInfo] = None
    scene_type: Optional[str] = None
