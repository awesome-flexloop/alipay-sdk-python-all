#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsOpenUserDTO import InsOpenUserDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneCommonOrderApplyModel(AlipayModel):
    biz_time: Optional[str] = None
    holder_user: Optional[InsOpenUserDTO] = None
    insured_user: Optional[InsOpenUserDTO] = None
    out_biz_no: Optional[str] = None
    partner_org_id: Optional[str] = None
    pre_order_id: Optional[str] = None
    product_plan_id: Optional[str] = None
