#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreativeRefuseExtendInfoRes import CreativeRefuseExtendInfoRes
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreativePageListRes(AlipayModel):
    ad_id: Optional[str] = None
    ad_name: Optional[str] = None
    audit_refuse_reason: Optional[str] = None
    creative_biz_status: Optional[str] = None
    creative_type: Optional[str] = None
    gmt_modified: Optional[str] = None
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    market_target_code: Optional[str] = None
    market_target_name: Optional[str] = None
    plan_id: Optional[str] = None
    plan_name: Optional[str] = None
    principal_id: Optional[str] = None
    punish_reason: Optional[str] = None
    refuse_extend_info_res: Optional[CreativeRefuseExtendInfoRes] = None
    risk_status: Optional[str] = None
    scene_code: Optional[str] = None
    status: Optional[str] = None
    template_id: Optional[str] = None
