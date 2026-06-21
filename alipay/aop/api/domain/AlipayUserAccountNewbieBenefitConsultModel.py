#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAccountNewbieBenefitConsultModel(AlipayModel):
    ext_info: Optional[str] = None
    mobile: Optional[str] = None
    mode: Optional[str] = None
    pid: Optional[str] = None
    scene_code: Optional[str] = None
    user_id: Optional[str] = None
