#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChannelPutPlanDTO(AlipayModel):
    activity_page: Optional[str] = None
    bill_way: Optional[str] = None
    channel_biz_id: Optional[str] = None
    channel_biz_id_str: Optional[str] = None
    channel_categorychannel_category: Optional[str] = None
    channel_id: Optional[str] = None
    creator_id: Optional[str] = None
    creator_name: Optional[str] = None
    crowd_ids: Optional[str] = None
    customize_page: Optional[str] = None
    exc_end_time: Optional[str] = None
    exc_start_time: Optional[str] = None
    exception_reason: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    gmt_plan_end: Optional[str] = None
    gmt_plan_start: Optional[str] = None
    id: Optional[str] = None
    modifier_id: Optional[str] = None
    modifier_name: Optional[str] = None
    name: Optional[str] = None
    page_type: Optional[str] = None
    plan_content: Optional[str] = None
    plan_source: Optional[str] = None
    reject_reason: Optional[str] = None
    repeat_times: Optional[str] = None
    status: Optional[str] = None
    tenant_code: Optional[str] = None
