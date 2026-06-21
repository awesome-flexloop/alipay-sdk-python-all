#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfcheckQueryModel(AlipayModel):
    auth_code: Optional[str] = None
    biz_source: Optional[str] = None
