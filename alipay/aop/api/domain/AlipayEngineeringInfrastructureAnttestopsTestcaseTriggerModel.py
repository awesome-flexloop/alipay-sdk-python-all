#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SceneData import SceneData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEngineeringInfrastructureAnttestopsTestcaseTriggerModel(AlipayModel):
    creator: Optional[str] = None
    env_enum: Optional[str] = None
    original_system: Optional[str] = None
    scene_data: Optional[SceneData] = None
    scene_id: Optional[str] = None
    sofa_group: Optional[str] = None
    test_case_id: Optional[str] = None
