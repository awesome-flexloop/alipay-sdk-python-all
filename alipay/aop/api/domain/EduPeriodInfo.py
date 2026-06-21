#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EduPeriodConfig import EduPeriodConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduPeriodInfo(AlipayModel):
    inst_id: Optional[str] = None
    period_config_list: Optional[List[EduPeriodConfig]] = None
    period_desc: Optional[str] = None
    period_id: Optional[str] = None
    period_name: Optional[str] = None
