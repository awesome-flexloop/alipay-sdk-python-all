#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudGeneralsaasFaceCheckQueryModel(AlipayModel):
    certify_id: Optional[str] = None
    need_alive_photo: Optional[str] = None
    need_attack_result: Optional[str] = None
    need_quality_score: Optional[str] = None
    need_score: Optional[str] = None
