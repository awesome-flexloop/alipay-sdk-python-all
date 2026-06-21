#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.WriteOffLeftRightDetailOpenApiDTO import WriteOffLeftRightDetailOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WriteOffProcessOrderOpenApiDTO(AlipayModel):
    out_biz_no: Optional[str] = None
    write_off_detail_open_api_list: Optional[List[WriteOffLeftRightDetailOpenApiDTO]] = None
