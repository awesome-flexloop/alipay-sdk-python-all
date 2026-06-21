#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FaceExtInfo import FaceExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozAuthenticationCustomerFtokenQueryModel(AlipayModel):
    biz_type: Optional[str] = None
    ext_info: Optional[FaceExtInfo] = None
    ftoken: Optional[str] = None
    zim_id: Optional[str] = None
