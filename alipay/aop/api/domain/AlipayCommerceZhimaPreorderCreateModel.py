#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceZhimaPreorderCreateModel(AlipayModel):
    alipay_store_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    biz_time: Optional[str] = None
    isv_pid: Optional[str] = None
    open_id: Optional[str] = None
    openapi_app_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    start_time: Optional[str] = None
    store_id: Optional[str] = None
    template_id: Optional[str] = None
    template_type: Optional[str] = None
    timeout_express: Optional[str] = None
