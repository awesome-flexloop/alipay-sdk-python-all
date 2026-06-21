#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcApprovalConfigQueryModel(AlipayModel):
    enterprise_id: Optional[str] = None
    payment_type: Optional[str] = None
    scene: Optional[str] = None
    scene_sub_category: Optional[str] = None
