#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcDepartmentUpgradeSubmitModel(AlipayModel):
    department_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    sub_enterprise_name: Optional[str] = None
    sub_identity: Optional[str] = None
    sub_identity_open_id: Optional[str] = None
    sub_identity_type: Optional[str] = None
