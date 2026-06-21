#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CraftsmanWorkOutIdOpenModel(AlipayModel):
    out_work_id: Optional[str] = None
    work_id: Optional[str] = None
