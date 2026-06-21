#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlescenterDocusignmultiCancelModel(AlipayModel):
    business_id: Optional[str] = None
    operator: Optional[str] = None
    reason: Optional[str] = None
    task_id: Optional[str] = None
