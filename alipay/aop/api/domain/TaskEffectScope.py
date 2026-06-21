#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskEffectScope(AlipayModel):
    scope_id: Optional[str] = None
    subject_list: Optional[str] = None
    subject_type: Optional[str] = None
