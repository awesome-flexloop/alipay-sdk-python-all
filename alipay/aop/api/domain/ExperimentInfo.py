#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DateData import DateData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExperimentInfo(AlipayModel):
    algo_group_detail_data: Optional[List[DateData]] = None
    control_group_detail_data: Optional[List[DateData]] = None
    end_date: Optional[str] = None
    experiment_id: Optional[str] = None
    flow: Optional[str] = None
    start_date: Optional[str] = None
