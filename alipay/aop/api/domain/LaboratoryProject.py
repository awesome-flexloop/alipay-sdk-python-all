#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LaboratoryProject(AlipayModel):
    abnormal_type: Optional[str] = None
    project_name: Optional[str] = None
    project_result: Optional[str] = None
    ref_interval: Optional[str] = None
    unit: Optional[str] = None
