#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FaceAbilityExtInfo import FaceAbilityExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozAuthenticationCustomerFaceabilityIdentifyModel(AlipayModel):
    ability: Optional[str] = None
    alg_ver: Optional[str] = None
    auth_img: Optional[str] = None
    biz_id: Optional[str] = None
    ext_info: Optional[FaceAbilityExtInfo] = None
    scene_code: Optional[str] = None
