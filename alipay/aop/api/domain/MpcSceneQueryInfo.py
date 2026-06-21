#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcSceneQueryInfo(AlipayModel):
    goods_id: Optional[str] = None
    last_operator: Optional[str] = None
    position_code: Optional[str] = None
    recomment_type: Optional[str] = None
    scene_description: Optional[str] = None
    scene_id: Optional[str] = None
    scene_project_name: Optional[str] = None
    status: Optional[str] = None
