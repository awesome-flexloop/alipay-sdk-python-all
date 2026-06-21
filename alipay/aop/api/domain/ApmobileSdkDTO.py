#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApmobileApiDetailDiffByApiNameDTO import ApmobileApiDetailDiffByApiNameDTO
from alipay.aop.api.domain.ApmobileSdkUsedDTO import ApmobileSdkUsedDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileSdkDTO(AlipayModel):
    api_used_num: Optional[str] = None
    sdk_api_used_diff_by_api_list: Optional[ApmobileApiDetailDiffByApiNameDTO] = None
    sdk_name: Optional[str] = None
    sdk_summary: Optional[str] = None
    sdk_used_list: Optional[List[ApmobileSdkUsedDTO]] = None
