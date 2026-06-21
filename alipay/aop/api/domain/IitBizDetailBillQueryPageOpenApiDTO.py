#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IitBizDetailBillQueryPageOpenApiDTO(AlipayModel):
    batch_no: Optional[str] = None
    biz_id: Optional[str] = None
    biz_scene_code: Optional[str] = None
    inst_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    period: Optional[str] = None
