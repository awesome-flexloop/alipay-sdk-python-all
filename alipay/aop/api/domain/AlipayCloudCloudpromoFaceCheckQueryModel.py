#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FaceCheckInitResult import FaceCheckInitResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoFaceCheckQueryModel(AlipayModel):
    biz_no: Optional[str] = None
    custom_id: Optional[str] = None
    env_data: Optional[str] = None
    face_check_init_resp: Optional[FaceCheckInitResult] = None
    instance_id: Optional[str] = None
    scene_type: Optional[str] = None
