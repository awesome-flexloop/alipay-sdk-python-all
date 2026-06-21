#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApmobileAppUsedApiDTO import ApmobileAppUsedApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileAppUsedApiDiffApiDescDTO(AlipayModel):
    app_used_api_dtos: Optional[List[ApmobileAppUsedApiDTO]] = None
    count: Optional[str] = None
    permission_name: Optional[str] = None
