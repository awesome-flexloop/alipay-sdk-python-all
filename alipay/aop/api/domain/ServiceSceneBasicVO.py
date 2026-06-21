#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ServiceSceneChannelVO import ServiceSceneChannelVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceSceneBasicVO(AlipayModel):
    channels: Optional[List[ServiceSceneChannelVO]] = None
    scene_info_id: Optional[str] = None
    scene_name: Optional[str] = None
    service_mode: Optional[str] = None
    service_scene_id: Optional[str] = None
    solution_code: Optional[str] = None
    status: Optional[str] = None
    tnt_inst_id: Optional[str] = None
