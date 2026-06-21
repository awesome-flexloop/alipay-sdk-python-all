#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApmobileDetectItemDTO import ApmobileDetectItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileDetectDetailDTO(AlipayModel):
    detect_item_list: Optional[List[ApmobileDetectItemDTO]] = None
    detect_item_problem_num: Optional[str] = None
    detect_item_sum: Optional[str] = None
    detect_item_type: Optional[str] = None
