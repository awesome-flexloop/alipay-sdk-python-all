#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchAbilityOrderInfoOpenApi(AlipayModel):
    access_type: Optional[str] = None
    app_name: Optional[str] = None
    app_status: Optional[str] = None
    audit_status: Optional[str] = None
    biz_id: Optional[str] = None
    box_status: Optional[str] = None
    brand_template_id: Optional[str] = None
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
    search_app_id: Optional[str] = None
    sepc_code: Optional[str] = None
    service_code: Optional[str] = None
    sub_service_desc: Optional[str] = None
    sub_service_name: Optional[str] = None
