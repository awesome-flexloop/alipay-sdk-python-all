#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftCtocSmscodeQueryModel(AlipayModel):
    id_no: Optional[str] = None
    id_type: Optional[str] = None
    sms_biz_scene: Optional[str] = None
