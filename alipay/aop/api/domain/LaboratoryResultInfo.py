#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LaboratoryResultInfo(AlipayModel):
    abnormal_type: Optional[str] = None
    project_name: Optional[str] = None
    ref_interval: Optional[str] = None
    result: Optional[str] = None
    unit: Optional[str] = None
