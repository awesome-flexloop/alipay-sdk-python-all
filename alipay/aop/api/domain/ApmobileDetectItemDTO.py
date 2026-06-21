#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileDetectItemDTO(AlipayModel):
    detect_item_conclusion: Optional[str] = None
    detect_item_desc: Optional[str] = None
    detect_item_step: Optional[str] = None
    detect_item_sub_type: Optional[str] = None
    evidence_text: Optional[str] = None
    expert_opinion: Optional[str] = None
