#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftOssPresignedurlGetModel(AlipayModel):
    business_date: Optional[str] = None
    file_size: Optional[str] = None
    scenario_type: Optional[str] = None
