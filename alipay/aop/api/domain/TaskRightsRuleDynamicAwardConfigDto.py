#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DynamicAwardConfigDataDto import DynamicAwardConfigDataDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskRightsRuleDynamicAwardConfigDto(AlipayModel):
    data_list: Optional[List[DynamicAwardConfigDataDto]] = None
    reach_always_award_count: Optional[str] = None
    reach_type: Optional[str] = None
