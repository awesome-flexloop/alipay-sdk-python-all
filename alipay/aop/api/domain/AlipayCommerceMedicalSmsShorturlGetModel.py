#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalSmsShorturlGetModel(AlipayModel):
    identity_id: Optional[str] = None
    identity_type: Optional[str] = None
    param_info: Optional[str] = None
    rule_id: Optional[str] = None
    scene: Optional[str] = None
    sub_scene: Optional[str] = None
