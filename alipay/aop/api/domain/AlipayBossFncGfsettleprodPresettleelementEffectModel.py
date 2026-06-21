#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodPresettleelementEffectModel(AlipayModel):
    enable_time: Optional[str] = None
    idempotent_no_list: Optional[str] = None
    source: Optional[str] = None
