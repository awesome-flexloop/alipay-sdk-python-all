#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DTAgentExtInfo import DTAgentExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DTAgentSceneParam(AlipayModel):
    scene_biz_args: Optional[List[DTAgentExtInfo]] = None
    scene_ext_info: Optional[DTAgentExtInfo] = None
    scene_name: Optional[str] = None
    scene_user_id: Optional[str] = None
