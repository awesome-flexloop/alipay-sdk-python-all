#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScenicExtInfo import ScenicExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDataQrCodeApplyModel(AlipayModel):
    biz_type: Optional[str] = None
    ext_info: Optional[List[ScenicExtInfo]] = None
    isv_pid: Optional[str] = None
    outer_biz_id: Optional[str] = None
    page_url: Optional[str] = None
    shop_id: Optional[str] = None
    source_code: Optional[str] = None
