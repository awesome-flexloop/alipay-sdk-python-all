#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayCodecAcodeDecodeUseModel(AlipayModel):
    acode_scene: Optional[str] = None
    biz_scene: Optional[str] = None
    device_id: Optional[str] = None
    dynamic_id: Optional[str] = None
    institution_type: Optional[str] = None
    lbs_info: Optional[str] = None
    scan_time: Optional[str] = None
    scene_no: Optional[str] = None
