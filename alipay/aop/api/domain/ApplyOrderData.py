#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SearchPartAgreeInfo import SearchPartAgreeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApplyOrderData(AlipayModel):
    access_type: Optional[str] = None
    app_name: Optional[str] = None
    appid: Optional[str] = None
    audit_reason: Optional[str] = None
    brand_template_id: Optional[str] = None
    create_time: Optional[str] = None
    is_old_data: Optional[str] = None
    latest: Optional[str] = None
    major_status: Optional[str] = None
    order_id: Optional[str] = None
    part_agree_info: Optional[List[SearchPartAgreeInfo]] = None
    scene_code: Optional[str] = None
    scene_name: Optional[str] = None
    service_code: Optional[str] = None
    status: Optional[str] = None
    sub_service_name: Optional[str] = None
