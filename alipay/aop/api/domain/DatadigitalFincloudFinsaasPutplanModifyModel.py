#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasPutplanModifyModel(AlipayModel):
    activity_page: Optional[str] = None
    activity_title: Optional[str] = None
    benefit_desc: Optional[str] = None
    bill_way: Optional[str] = None
    channel_id: Optional[str] = None
    crowd_ids: Optional[str] = None
    customize_page: Optional[str] = None
    detail_page_title: Optional[str] = None
    end_time: Optional[str] = None
    id: Optional[str] = None
    modifier_id: Optional[str] = None
    modifier_name: Optional[str] = None
    name: Optional[str] = None
    page_type: Optional[str] = None
    pic_url: Optional[str] = None
    rule_text: Optional[str] = None
    start_time: Optional[str] = None
    task_id: Optional[str] = None
    tenant_code: Optional[str] = None
