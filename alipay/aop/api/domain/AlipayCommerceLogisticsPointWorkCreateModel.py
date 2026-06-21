#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.WorkPlace import WorkPlace
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsPointWorkCreateModel(AlipayModel):
    expire_time: Optional[str] = None
    work_biz_no: Optional[str] = None
    work_place_list: Optional[List[WorkPlace]] = None
    work_point_id: Optional[str] = None
