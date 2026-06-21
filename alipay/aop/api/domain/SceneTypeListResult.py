#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SceneTypeVO import SceneTypeVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneTypeListResult(AlipayModel):
    scene_type_list: Optional[List[SceneTypeVO]] = None
