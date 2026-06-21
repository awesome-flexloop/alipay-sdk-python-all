#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HitDialogue import HitDialogue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RuleHitResult(AlipayModel):
    hit_dialogues: Optional[List[HitDialogue]] = None
    notice: Optional[str] = None
    risk_level: Optional[str] = None
    rule_code: Optional[str] = None
