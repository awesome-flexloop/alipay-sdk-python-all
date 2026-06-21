#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEcommercePreorderCloseModel(AlipayModel):
    order_id: Optional[str] = None
    partner_org_id: Optional[str] = None
    pre_order_ids: Optional[str] = None
