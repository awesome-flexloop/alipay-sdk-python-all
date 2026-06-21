#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreativeRefuseExtendInfo import CreativeRefuseExtendInfo
from alipay.aop.api.domain.MaterialDetail import MaterialDetail
from alipay.aop.api.domain.TextInstance import TextInstance
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreativeDetail(AlipayModel):
    action_type: Optional[str] = None
    audit_order_id: Optional[str] = None
    batch_tag: Optional[str] = None
    click: Optional[str] = None
    cost: Optional[str] = None
    creative_id: Optional[str] = None
    creative_outer_id: Optional[str] = None
    desc_list: Optional[List[TextInstance]] = None
    extend_info: Optional[str] = None
    group_outer_id: Optional[str] = None
    img_list: Optional[List[MaterialDetail]] = None
    impression: Optional[str] = None
    lbs_list: Optional[str] = None
    name: Optional[str] = None
    plan_outer_id: Optional[str] = None
    principal_id: Optional[str] = None
    refuse_extend_info: Optional[CreativeRefuseExtendInfo] = None
    refuse_reason: Optional[str] = None
    region_list: Optional[str] = None
    status: Optional[str] = None
    store_id: Optional[str] = None
    target_app_id: Optional[str] = None
    target_url: Optional[str] = None
    template_id: Optional[str] = None
    title_list: Optional[List[TextInstance]] = None
    user_id: Optional[str] = None
    video_list: Optional[List[MaterialDetail]] = None
