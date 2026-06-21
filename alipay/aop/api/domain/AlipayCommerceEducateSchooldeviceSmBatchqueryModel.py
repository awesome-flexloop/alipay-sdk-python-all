#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSchooldeviceSmBatchqueryModel(AlipayModel):
    activity_code: Optional[str] = None
    biz_code: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    sm_cn_name: Optional[str] = None
    sm_id: Optional[str] = None
    status: Optional[str] = None
