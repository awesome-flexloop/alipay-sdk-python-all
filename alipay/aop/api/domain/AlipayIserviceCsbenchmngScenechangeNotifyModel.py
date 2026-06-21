#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ServiceSceneBasicVO import ServiceSceneBasicVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCsbenchmngScenechangeNotifyModel(AlipayModel):
    service_scene_list: Optional[List[ServiceSceneBasicVO]] = None
