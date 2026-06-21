#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundFlexiblestaffingEmployeehomeUnsignModel(AlipayModel):
    biz_scene: Optional[str] = None
    principal_open_id: Optional[str] = None
    principal_user_id: Optional[str] = None
    product_code: Optional[str] = None
    target_id: Optional[str] = None
    terminate_type: Optional[str] = None
