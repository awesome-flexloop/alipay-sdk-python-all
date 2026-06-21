#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMerchantOperatorModifyModel(AlipayModel):
    auth_code: Optional[str] = None
    department_id: Optional[str] = None
    discount_limit_unit: Optional[str] = None
    discount_limit_value: Optional[str] = None
    free_limit_unit: Optional[str] = None
    free_limit_value: Optional[str] = None
    gender: Optional[str] = None
    job_type: Optional[str] = None
    mobile: Optional[str] = None
    operator_id: Optional[str] = None
    operator_name: Optional[str] = None
    role_id: Optional[str] = None
