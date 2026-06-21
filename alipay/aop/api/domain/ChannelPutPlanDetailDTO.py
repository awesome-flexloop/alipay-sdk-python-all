#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ChannelPutPlanCrowdDTO import ChannelPutPlanCrowdDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChannelPutPlanDetailDTO(AlipayModel):
    activity_page: Optional[str] = None
    activity_page_name: Optional[str] = None
    activity_page_url: Optional[str] = None
    activity_title: Optional[str] = None
    benefit_desc: Optional[str] = None
    bill_way: Optional[str] = None
    channel_code: Optional[str] = None
    channel_id: Optional[str] = None
    channel_name: Optional[str] = None
    creator_id: Optional[str] = None
    creator_name: Optional[str] = None
    crowd_ids: Optional[str] = None
    crowd_info: Optional[List[ChannelPutPlanCrowdDTO]] = None
    customize_page: Optional[str] = None
    detail_page_title: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    gmt_plan_end: Optional[str] = None
    gmt_plan_start: Optional[str] = None
    id: Optional[str] = None
    modifier_id: Optional[str] = None
    modifier_name: Optional[str] = None
    name: Optional[str] = None
    page_type: Optional[str] = None
    pic_url: Optional[str] = None
    reject_reason: Optional[str] = None
    rule_text: Optional[str] = None
    status: Optional[str] = None
    task_id: Optional[str] = None
    task_name: Optional[str] = None
    tenant_code: Optional[str] = None
