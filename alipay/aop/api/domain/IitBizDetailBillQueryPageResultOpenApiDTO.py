#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IitBizDetailBillDetailOpenApiDTO import IitBizDetailBillDetailOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IitBizDetailBillQueryPageResultOpenApiDTO(AlipayModel):
    calc_finish: Optional[str] = None
    datas: Optional[List[IitBizDetailBillDetailOpenApiDTO]] = None
    total_count: Optional[str] = None
