#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PermissionSetVO import PermissionSetVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FrontProductVO(AlipayModel):
    permission_set_list: Optional[List[PermissionSetVO]] = None
    product_code: Optional[str] = None
    product_name: Optional[str] = None
