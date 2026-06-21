#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScenicFaceInfo import ScenicFaceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateFacefeatureDeleteModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_id: Optional[str] = None
    ext_info: Optional[str] = None
    group_id: Optional[str] = None
    inst_id: Optional[str] = None
    isv_name: Optional[str] = None
    scenic_face_info: Optional[List[ScenicFaceInfo]] = None
