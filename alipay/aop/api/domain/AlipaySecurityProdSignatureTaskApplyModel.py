#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SignDataInfo import SignDataInfo
from alipay.aop.api.domain.SignTask import SignTask
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdSignatureTaskApplyModel(AlipayModel):
    biz_app: Optional[str] = None
    biz_id: Optional[str] = None
    biz_info: Optional[str] = None
    biz_product: Optional[str] = None
    order_type: Optional[str] = None
    service_version: Optional[str] = None
    sign_data_list: Optional[List[SignDataInfo]] = None
    sign_task_list: Optional[List[SignTask]] = None
    sign_task_type: Optional[str] = None
