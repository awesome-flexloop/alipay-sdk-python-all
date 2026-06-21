#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ComplexLabelRule import ComplexLabelRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicGroupModifyModel(AlipayModel):
    group_id: Optional[str] = None
    label_rule: Optional[List[ComplexLabelRule]] = None
    name: Optional[str] = None
