#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsEmployee import InsEmployee
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEmploymentGroupsuborderAddModel(AlipayModel):
    employee_list: Optional[List[InsEmployee]] = None
    out_biz_no: Optional[str] = None
    partner_org_id: Optional[str] = None
    scene_code: Optional[str] = None
    summary_order_no: Optional[str] = None
