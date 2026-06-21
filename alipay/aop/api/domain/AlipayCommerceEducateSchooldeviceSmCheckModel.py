#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSchooldeviceSmCheckModel(AlipayModel):
    activity_code: Optional[str] = None
    biz_code: Optional[str] = None
    sm_id: Optional[str] = None
