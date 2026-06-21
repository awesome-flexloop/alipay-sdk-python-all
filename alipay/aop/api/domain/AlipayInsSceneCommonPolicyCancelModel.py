#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneCommonPolicyCancelModel(AlipayModel):
    biz_id: Optional[str] = None
    partner_org_id: Optional[str] = None
    policy_no: Optional[str] = None
    pre_order_id: Optional[str] = None
