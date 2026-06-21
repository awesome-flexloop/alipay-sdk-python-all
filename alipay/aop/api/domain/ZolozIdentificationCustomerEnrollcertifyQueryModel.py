#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozIdentificationCustomerEnrollcertifyQueryModel(AlipayModel):
    biz_id: Optional[str] = None
    face_type: Optional[str] = None
    need_img: Optional[str] = None
    zim_id: Optional[str] = None
