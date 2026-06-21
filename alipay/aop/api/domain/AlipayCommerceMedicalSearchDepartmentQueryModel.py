#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalSearchDepartmentQueryModel(AlipayModel):
    channel_code: Optional[str] = None
    key_type: Optional[str] = None
    page_key: Optional[str] = None
    scene_code: Optional[str] = None
