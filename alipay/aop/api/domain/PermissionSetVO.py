#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApiInfoVO import ApiInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PermissionSetVO(AlipayModel):
    api_info_list: Optional[List[ApiInfoVO]] = None
    permission_code: Optional[str] = None
    permission_name: Optional[str] = None
