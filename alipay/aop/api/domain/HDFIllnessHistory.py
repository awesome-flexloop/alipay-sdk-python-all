#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HDFIllnessHistory(AlipayModel):
    medical_history_desc: Optional[str] = None
    medical_history_type: Optional[str] = None
