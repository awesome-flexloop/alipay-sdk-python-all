#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AxfItemCategoryQualification(AlipayModel):
    param_description: Optional[str] = None
    qualification_content: Optional[str] = None
    qualification_name: Optional[str] = None
    qualification_type: Optional[str] = None
