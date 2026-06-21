#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAmpeMiniappUnbindModel(AlipayModel):
    mini_app_id: Optional[str] = None
    mobile_app_id: Optional[str] = None
    scene_code: Optional[str] = None
