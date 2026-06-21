#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommonKeyword import CommonKeyword
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryGovFastmodeSyncModel(AlipayModel):
    biz_type: Optional[str] = None
    desensitization: Optional[str] = None
    keyword_list: Optional[List[CommonKeyword]] = None
    open_id: Optional[str] = None
    org_code: Optional[str] = None
    user_id: Optional[str] = None
