#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpRiskInfoIdentifyModel(AlipayModel):
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    scene_code: Optional[str] = None
