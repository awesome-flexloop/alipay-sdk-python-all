#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderExpoCoilBindModel(AlipayModel):
    activity_code: Optional[str] = None
    coil_no: Optional[str] = None
    jump_url: Optional[str] = None
    scene_name: Optional[str] = None
    solution_code: Optional[str] = None
