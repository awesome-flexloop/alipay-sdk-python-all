#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoFaceCheckCreateModel(AlipayModel):
    biz_no: Optional[str] = None
    custom_id: Optional[str] = None
    env_data: Optional[str] = None
    instance_id: Optional[str] = None
    scene_type: Optional[str] = None
