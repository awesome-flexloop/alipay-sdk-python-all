#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AvailableSeatModel import AvailableSeatModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AvailableResourceModel(AlipayModel):
    error_msg: Optional[str] = None
    resources: Optional[List[AvailableSeatModel]] = None
    skill_group_code: Optional[str] = None
    skill_group_name: Optional[str] = None
