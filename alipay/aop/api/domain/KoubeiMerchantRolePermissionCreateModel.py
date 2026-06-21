#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessPermission import BusinessPermission
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMerchantRolePermissionCreateModel(AlipayModel):
    auth_code: Optional[str] = None
    permissions_to_add: Optional[List[BusinessPermission]] = None
    permissions_to_delete: Optional[List[BusinessPermission]] = None
    principal_id: Optional[str] = None
    principal_type: Optional[str] = None
