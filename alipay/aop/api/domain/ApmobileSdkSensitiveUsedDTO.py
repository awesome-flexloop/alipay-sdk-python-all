#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApmobileAppUsedApiDTO import ApmobileAppUsedApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileSdkSensitiveUsedDTO(AlipayModel):
    app_used_api_dtos: Optional[List[ApmobileAppUsedApiDTO]] = None
    permission_id: Optional[str] = None
    sdk_name: Optional[str] = None
    sdk_used_num: Optional[str] = None
