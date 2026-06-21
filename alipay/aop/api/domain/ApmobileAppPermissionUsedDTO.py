#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApmobileAppUsedApiDiffApiDescDTO import ApmobileAppUsedApiDiffApiDescDTO
from alipay.aop.api.domain.ApmobileSdkSensitiveUsedDTO import ApmobileSdkSensitiveUsedDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileAppPermissionUsedDTO(AlipayModel):
    app_used_api_diff_api_desc_dtos: Optional[List[ApmobileAppUsedApiDiffApiDescDTO]] = None
    app_used_num: Optional[str] = None
    is_applied: Optional[str] = None
    is_used: Optional[str] = None
    permission_code: Optional[str] = None
    permission_name: Optional[str] = None
    sdk_sensitive_used_list: Optional[List[ApmobileSdkSensitiveUsedDTO]] = None
