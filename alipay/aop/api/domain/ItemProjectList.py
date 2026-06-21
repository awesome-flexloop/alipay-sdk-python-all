#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemProjectList(AlipayModel):
    check_result: Optional[str] = None
    indicators_range: Optional[str] = None
    indicators_unit: Optional[str] = None
    project_code: Optional[str] = None
    project_name: Optional[str] = None
