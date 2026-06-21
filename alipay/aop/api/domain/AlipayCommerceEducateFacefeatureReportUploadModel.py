#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateFacefeatureReportUploadModel(AlipayModel):
    aes_cypher: Optional[str] = None
    auth_img: Optional[str] = None
    biz_code: Optional[str] = None
    device_num: Optional[str] = None
    inst_id: Optional[str] = None
    isv_name: Optional[str] = None
    scene_code: Optional[str] = None
    z_face_info: Optional[str] = None
