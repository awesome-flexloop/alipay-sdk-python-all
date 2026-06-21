#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalServicepackageGrantbyphonenoCreateModel(AlipayModel):
    effect_days: Optional[str] = None
    phone_no: Optional[str] = None
    project_id: Optional[str] = None
