#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApmobileApiDetailDTO import ApmobileApiDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileUseApiDTO(AlipayModel):
    api_used_num: Optional[str] = None
    app_used_api_dto_list: Optional[List[ApmobileApiDetailDTO]] = None
    sdk_api_name: Optional[str] = None
