#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandItemSecurityQueryModel(AlipayModel):
    front_category_id: Optional[str] = None
    scene: Optional[str] = None
    status: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
