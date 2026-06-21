#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApmobileApiDetailDTO import ApmobileApiDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileApiDetailDiffByApiNameDTO(AlipayModel):
    api_name: Optional[str] = None
    api_type: Optional[str] = None
    app_used_api_dto_list: Optional[ApmobileApiDetailDTO] = None
    count: Optional[str] = None
