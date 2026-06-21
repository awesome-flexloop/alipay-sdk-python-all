#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.WriteOffProcessDetailResponseOpenApiDTO import WriteOffProcessDetailResponseOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WriteOffProcessResponseOpenApiDTO(AlipayModel):
    detail_list: Optional[List[WriteOffProcessDetailResponseOpenApiDTO]] = None
    out_biz_no: Optional[str] = None
