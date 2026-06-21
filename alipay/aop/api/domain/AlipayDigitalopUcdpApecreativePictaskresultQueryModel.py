#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalopUcdpApecreativePictaskresultQueryModel(AlipayModel):
    group_id: Optional[str] = None
    project_id: Optional[str] = None
