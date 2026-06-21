#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskVerifyidentityApplyModel(AlipayModel):
    account_id: Optional[str] = None
    account_name: Optional[str] = None
    account_type: Optional[str] = None
    biz_id: Optional[str] = None
    biz_params: Optional[str] = None
    scene_code: Optional[str] = None
    validate_product_group: Optional[str] = None
