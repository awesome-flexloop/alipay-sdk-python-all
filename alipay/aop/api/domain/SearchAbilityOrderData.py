#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SearchAbilityOrderInfoOpenApi import SearchAbilityOrderInfoOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchAbilityOrderData(AlipayModel):
    access_type: Optional[str] = None
    app_name: Optional[str] = None
    app_status: Optional[str] = None
    appid: Optional[str] = None
    apply_id: Optional[str] = None
    apply_type: Optional[str] = None
    audit_status: Optional[str] = None
    biz_id: Optional[str] = None
    box_status: Optional[str] = None
    brand_template_id: Optional[str] = None
    children: Optional[List[SearchAbilityOrderInfoOpenApi]] = None
    data_key: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    is_old_data: Optional[str] = None
    major_status: Optional[str] = None
    online_time: Optional[str] = None
    open_status: Optional[str] = None
    operator: Optional[str] = None
    reject_reason: Optional[str] = None
    scene_code: Optional[str] = None
    scene_name: Optional[str] = None
    service_code: Optional[str] = None
    sub_service_desc: Optional[str] = None
    sub_service_name: Optional[str] = None
