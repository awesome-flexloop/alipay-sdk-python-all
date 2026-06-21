#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneCommonRunningcontractQueryModel(AlipayModel):
    partner_org_id: Optional[str] = None
    product_plan_id: Optional[str] = None
    subject_id: Optional[str] = None
    subject_type: Optional[str] = None
    user_id: Optional[str] = None
